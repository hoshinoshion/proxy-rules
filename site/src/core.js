// 配置生成的纯逻辑，不依赖页面，由 site/test/core.test.mjs 测试。
// items 是用户排好序的 [{id, policy}]，rules 是 data.json 里规则的 Map（id → 规则），order 是排序约束。

export const defaultPolicy = (rule) => rule.policy || rule.name;

/** 去掉因为同时选了某个规则而不适用的约束（见 build_site.py 的 ORDER_UNLESS）。 */
const active = (order, items) => order.filter((c) => !c.unless || !items.some((x) => x.id === c.unless));

const position = (items) => new Map(items.map((x, i) => [x.id, i]));

/** 顺序写错且策略不同的地方。策略相同时先后不影响结果，不提示。 */
export function findIssues(items, rules, order) {
  const pos = position(items);
  const policy = new Map(items.map((x) => [x.id, x.policy]));
  const out = [];
  for (const { before, after, why } of active(order, items)) {
    if (!pos.has(before) || !pos.has(after) || policy.get(before) === policy.get(after)) continue;
    if (pos.get(before) > pos.get(after)) out.push({ before, after, why });
  }
  // 固定位置的规则：局域网、广告在前，海外域名、国内域名在后
  const tier = (x) => rules.get(x.id).tier;
  const first = new Map();
  items.forEach((x, i) => {
    if (tier(x) >= 2) return;
    const wrong = items.slice(0, i).find((y) => tier(y) > tier(x) && y.policy !== x.policy);
    if (wrong) first.set(x.id, { before: x.id, after: wrong.id, why: `「${rules.get(x.id).name}」应放在最前面` });
  });
  items.forEach((x, i) => {
    if (tier(x) <= 2) return;
    const wrong = items.slice(i + 1).find((y) => tier(y) < tier(x) && tier(y) >= 2 && y.policy !== x.policy);
    if (wrong) first.set(x.id, { before: wrong.id, after: x.id, why: `「${rules.get(x.id).name}」是兜底规则，应放在最后` });
  });
  return [...out, ...first.values()];
}

/** 已被合集包含、策略又相同，删掉也不影响结果的规则。 */
export function findRedundant(items, rules, order) {
  const pos = position(items);
  order = active(order, items);
  const out = [];
  for (const parent of items) {
    for (const id of rules.get(parent.id).includes) {
      if (!pos.has(id) || items[pos.get(id)].policy !== parent.policy) continue;
      const child = items[pos.get(id)];
      // 夹在中间的其他规则会抢走这部分流量时，单独写出来是有用的（如 Windows 更新要先于 Xbox）
      const needed = order.some((c) => c.before === id && c.after !== parent.id && pos.has(c.after)
        && pos.get(c.after) < pos.get(parent.id) && items[pos.get(c.after)].policy !== child.policy);
      if (!needed && !out.some((x) => x.id === id)) out.push({ id, parent: parent.id });
    }
  }
  return out;
}

/** 按约束排序，尽量保持用户现有的先后。 */
export function sortItems(items, rules, order) {
  order = active(order, items);
  const out = [];
  const tiers = [...new Set(items.map((x) => rules.get(x.id).tier))].sort((a, b) => a - b);
  for (const t of tiers) {
    const left = items.filter((x) => rules.get(x.id).tier === t);
    while (left.length) {
      const ids = new Set(left.map((x) => x.id));
      const blocked = new Set(order.filter((c) => ids.has(c.before) && ids.has(c.after)).map((c) => c.after));
      const i = left.findIndex((x) => !blocked.has(x.id)); // 构建时已确认约束没有循环，一定找得到
      out.push(...left.splice(i, 1));
    }
  }
  return out;
}

/** 新规则的插入位置：排在必须后于它的第一个规则之前，没有时排在同类最后。不改动已有规则的顺序。 */
export function insertItem(items, item, rules, order) {
  const tier = rules.get(item.id).tier;
  const later = new Set(active(order, [...items, item]).filter((c) => c.before === item.id).map((c) => c.after));
  let i = items.findIndex((x) => later.has(x.id) || rules.get(x.id).tier > tier);
  if (i < 0) i = items.length;
  return [...items.slice(0, i), item, ...items.slice(i)];
}

export function policyError(policy) {
  if (!policy.trim()) return "策略不能为空";
  if (/[,\n\r]/.test(policy)) return "策略名不能包含逗号";
  return "";
}

// YAML 普通标量里不能出现的写法才加引号
const yaml = (s) => (/: |:$| #|^[\s'"&*!|>%@`{}[\]#?-]|\s$/.test(s) ? `'${s.replaceAll("'", "''")}'` : s);

const url = (base, tool, id, file) => (base.site ? `${base.site}/${tool}/${file}` : `${base.url}/${tool}/${id}/${file}`);

function mihomoFiles(rule, format) {
  const files = rule.files.mihomo;
  const find = (kind) => files.find(([, k]) => k === `${kind}（mrs）`) || files.find(([, k]) => k === kind);
  const entry = ([file, kind], key) => ({
    key, file, behavior: kind.replace("（mrs）", ""),
    format: file.endsWith(".mrs") ? "mrs" : file.endsWith(".yaml") ? "yaml" : "text",
  });
  if (rule.large || format !== "split") return [entry(files[0], rule.id)];
  return ["domain", "ipcidr"].flatMap((kind) => (find(kind) ? [entry(find(kind), `${rule.id}-${kind}`)] : []));
}

/** 返回 [{title, text}]，每段可以单独复制。base 是 {site: 域名} 或 {url: 前缀}。 */
export function generate(items, rules, { tool, base, format, tail, final }) {
  if (tool === "surge") {
    const lines = items.map(({ id, policy }) => {
      const rule = rules.get(id);
      const [file, kind] = rule.files.surge[0];
      return `${kind},${url(base, "surge", id, file)},${policy.trim()}`;
    });
    if (tail) lines.push("GEOIP,CN,DIRECT", `FINAL,${final.trim()}`);
    return [{ title: "[Rule]", text: ["[Rule]", ...lines].join("\n") }];
  }
  const providers = ["rule-providers:"];
  const list = ["rules:"];
  for (const { id, policy } of items) {
    for (const f of mihomoFiles(rules.get(id), format)) {
      const key = /^\d+$/.test(f.key) ? `"${f.key}"` : f.key;
      providers.push(`  ${key}:`, "    type: http", `    behavior: ${f.behavior}`, `    format: ${f.format}`,
        `    url: ${url(base, "mihomo", id, f.file)}`, `    path: ./rules/${f.file}`, "    interval: 86400");
      list.push(`  - ${yaml(`RULE-SET,${f.key},${policy.trim()}${f.behavior === "ipcidr" ? ",no-resolve" : ""}`)}`);
    }
  }
  if (tail) list.push("  - GEOIP,CN,DIRECT", `  - ${yaml(`MATCH,${final.trim()}`)}`);
  return [{ title: "rule-providers", text: providers.join("\n") }, { title: "rules", text: list.join("\n") }];
}
