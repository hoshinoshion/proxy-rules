// 配置生成的纯逻辑，不依赖页面，由 site/test/core.test.mjs 测试。
// items 是用户排好序的 [{id, policy}]，rules 是 data.json 里规则的 Map（id → 规则），order 是排序约束。

export const defaultPolicy = (rule) => rule.target;

/** 对当前选择适用的约束，不含偏好（见 build_site.py 的 ORDER_UNLESS 和 order_constraints）。 */
const active = (order, items) => order.filter((c) => !c.prefer && (!c.unless || !items.some((x) => x.id === c.unless)));

const position = (items) => new Map(items.map((x, i) => [x.id, i]));

const samePolicy = (a, b) => a.policy.trim() === b.policy.trim();

/** 顺序写错且策略不同的地方，text 说明后果。策略相同，或重叠的部分已被更前面的规则匹配时，先后不影响结果，不提示。 */
export function findIssues(items, rules, order) {
  const pos = position(items);
  const name = (id) => rules.get(id).name;
  const out = [];
  for (const { before, after, hosts, covers } of active(order, items)) {
    const [i, j] = [pos.get(before), pos.get(after)];
    if (i === undefined || j === undefined || i < j || samePolicy(items[i], items[j])) continue;
    if (covers?.every((ids) => ids.some((id) => pos.get(id) < j))) continue;
    out.push({ before, after, text: hosts ? `${hosts.trimEnd()} 现在会走「${name(after)}」的策略` : `现在会走「${name(after)}」的策略，单独设置不生效` });
  }
  // 固定位置的规则：局域网、广告在前，海外域名、国内域名在后
  const tier = (x) => rules.get(x.id).tier;
  const first = new Map();
  items.forEach((x, i) => {
    if (tier(x) >= 2) return;
    const wrong = items.slice(0, i).find((y) => tier(y) > tier(x) && !samePolicy(x, y));
    if (wrong) first.set(x.id, { before: x.id, after: wrong.id, text: `「${name(x.id)}」应放在最前面` });
  });
  items.forEach((x, i) => {
    if (tier(x) <= 2) return;
    const wrong = items.slice(i + 1).find((y) => tier(y) < tier(x) && tier(y) >= 2 && !samePolicy(x, y));
    if (wrong) first.set(x.id, { before: wrong.id, after: x.id, text: `「${name(x.id)}」是兜底规则，应放在最后` });
  });
  return [...out, ...first.values()];
}

/** 两个合集都包含、又没有单独选的规则会跟着哪个合集走。只是说明，不算顺序错误。 */
export function findShared(items, order) {
  const pos = position(items);
  const out = [];
  for (const { before, after, prefer } of order) {
    const [i, j] = [pos.get(before), pos.get(after)];
    if (!prefer || i === undefined || j === undefined || samePolicy(items[i], items[j])) continue;
    const ids = prefer.filter((id) => !pos.has(id));
    if (ids.length) out.push({ ids, first: i < j ? before : after, second: i < j ? after : before });
  }
  return out;
}

/** 已被合集包含、策略又相同，删掉也不影响结果的规则。 */
export function findRedundant(items, rules, order) {
  const pos = position(items);
  order = active(order, items);
  const out = [];
  for (const parent of items) {
    for (const id of rules.get(parent.id).includes) {
      if (!pos.has(id) || !samePolicy(items[pos.get(id)], parent)) continue;
      const child = items[pos.get(id)];
      // 夹在中间的其他规则会抢走这部分流量时，单独写出来是有用的（如 Windows 更新要先于 Xbox）
      const needed = order.some((c) => c.before === id && c.after !== parent.id && pos.has(c.after)
        && pos.get(c.after) < pos.get(parent.id) && !samePolicy(items[pos.get(c.after)], child));
      if (!needed && !out.some((x) => x.id === id)) out.push({ id, parent: parent.id });
    }
  }
  return out;
}

/** 排序时遵守的先后，返回 Map（规则 id → 要写在它后面的规则）。
 *  prefer 决定偏好的方向：传入一条偏好，返回 [前, 后]，不需要时返回空。和必须遵守的先后冲突时放弃偏好。 */
function edges(items, rules, order, prefer) {
  const has = new Set(items.map((x) => x.id));
  const hard = active(order, items).filter((c) => has.has(c.before) && has.has(c.after));
  const later = new Map(items.map((x) => [x.id, new Set()]));
  // before 包含的更细的规则已接走重叠部分时，这条不必遵守（只看 before 包含的规则，避免两条互相抵消）
  const inner = ({ before, after }, id) => rules.get(before).includes.includes(id) && hard.some((c) => c.before === id && c.after === after);
  for (const c of hard) if (!c.covers?.every((ids) => ids.some((id) => inner(c, id)))) later.get(c.before).add(c.after);
  for (const c of order) {
    const pair = c.prefer && has.has(c.before) && has.has(c.after) && prefer(c);
    if (pair && !reach(later, pair[1]).has(pair[0])) later.get(pair[0]).add(pair[1]);
  }
  return later;
}

/** 从 id 出发，直接或间接要写在它后面的规则。 */
function reach(later, id) {
  const seen = new Set();
  const todo = [id];
  while (todo.length) for (const x of later.get(todo.pop())) if (!seen.has(x)) { seen.add(x); todo.push(x); }
  return seen;
}

/** 按约束排序，尽量保持用户现有的先后。defaults 为 true 时偏好也恢复成默认方向，用于没有用户顺序可参考的场合。 */
export function sortItems(items, rules, order, defaults = false) {
  const pos = position(items);
  const later = edges(items, rules, order, ({ before, after }) => (defaults || pos.get(before) < pos.get(after) ? [before, after] : [after, before]));
  const out = [];
  const tiers = [...new Set(items.map((x) => rules.get(x.id).tier))].sort((a, b) => a - b);
  for (const t of tiers) {
    const left = items.filter((x) => rules.get(x.id).tier === t);
    while (left.length) {
      const blocked = new Set(left.flatMap((x) => [...later.get(x.id)]));
      const i = left.findIndex((x) => !blocked.has(x.id)); // 构建时已确认约束没有循环，一定找得到
      out.push(...left.splice(i, 1));
    }
  }
  return out;
}

/** 新规则的插入位置：排在必须后于它的第一个规则之前，没有时排在同类最后。
 *  应先于它的规则如果写在这个位置之后，一并移到它前面；其他规则的顺序不变。 */
export function insertItem(items, item, rules, order) {
  const later = edges([...items, item], rules, order, ({ before, after }) => (before === item.id || after === item.id) && [before, after]);
  const { tier } = rules.get(item.id);
  let i = items.findIndex((x) => later.get(item.id).has(x.id) || rules.get(x.id).tier > tier);
  if (i < 0) i = items.length;
  const early = items.slice(i).filter((x) => reach(later, x.id).has(item.id));
  return [...items.slice(0, i), ...early, item, ...items.slice(i).filter((x) => !early.includes(x))];
}

export function policyError(policy) {
  if (!policy.trim()) return "策略不能为空";
  if (/[,\n\r]/.test(policy)) return "策略名不能包含逗号";
  return "";
}

// ---- 策略组 ----
// 规则用到的组默认跟随同一份「默认设置」（defaults），改一次全部生效。groups 里只存例外：
// {name, type, members, all, filter} 是单独修改过或新加的组；{name, follow: true, first} 仍跟随默认设置，只把 first 排到第一个。

export const GROUP_TYPES = { select: "手动选择", "url-test": "自动测速", fallback: "故障转移", "load-balance": "负载均衡" };
export const BUILTIN = new Set(["DIRECT", "REJECT", "REJECT-DROP"]);
export const MAIN = "@main"; // 默认设置里代表主策略组，主策略组改名后不用跟着改
export const DEFAULTS = { type: "select", members: ["DIRECT", MAIN], all: false, filter: "" };

const region = (code, names) => ({ name: code, label: names[0], filter: [`(?<![A-Za-z])${code}(?![A-Za-z])`, ...names].join("|") });
export const REGIONS = [
  region("HK", ["香港", "Hong Kong", "🇭🇰"]),
  region("JP", ["日本", "Japan", "🇯🇵", "东京", "大阪", "Tokyo", "Osaka"]),
  region("US", ["美国", "United States", "🇺🇸", "美國", "洛杉矶", "硅谷", "圣何塞", "西雅图", "纽约", "芝加哥"]),
  region("SG", ["新加坡", "Singapore", "🇸🇬", "狮城"]),
  region("TW", ["台湾", "Taiwan", "🇹🇼", "台灣", "臺灣"]),
  region("KR", ["韩国", "Korea", "🇰🇷", "韓國", "首尔", "Seoul"]),
];
// 机场放在节点列表里的提示条目（剩余流量、到期时间等），不是能用的节点
const INFO = "剩余|已用|流量[:：]|到期|过期|重置|套餐|官网|Traffic|Expire";
REGIONS.push({ name: "Others", label: "其他地区", filter: `^(?!.*(?:${REGIONS.map((r) => r.filter).join("|")}|${INFO}))` });
/** 家宽、商宽、星链、蜂窝网络等特殊线路。5G 后面不能是字母、前面不能是数字，避免匹配到 5Gbps、15G 流量。 */
export const SPECIAL = {
  name: "Special", label: "特殊节点",
  filter: "家宽|家寬|家庭|住宅|商宽|商寬|商业宽带|星链|星鏈|蜂窝|Starlink|StarLink|Residential|(?<![A-Za-z])(?:ISP|LTE)(?![A-Za-z])|(?<![0-9.])[45]G(?![A-Za-z])",
};
/** 可以直接勾选的节点组，页面上按这里的顺序显示，生成的配置按勾选的先后排列。 */
export const PRESETS = [...REGIONS, SPECIAL];

/** 早期版本保存的地区筛选词较少，换成现在的；用户自己改过的不动。 */
export function refreshFilters(groups) {
  return groups.map((g) => {
    const r = REGIONS.find((x) => x.name === g.name);
    return !g.follow && r && g.filter?.includes(r.label) && r.filter.startsWith(g.filter) ? { ...g, filter: r.filter } : g;
  });
}

/** 主策略组：其余流量走的那个组，其他组默认都能选到它。 */
export const mainGroup = (final) => (final.trim() && !BUILTIN.has(final.trim()) ? final.trim() : "PROXY");

const toFirst = (members, first) => (members.includes(first) ? [first, ...members.filter((m) => m !== first)] : members);

/** 是不是从预设里勾选的节点组。同名但跟随默认设置的是规则用到的普通组。 */
export const isPreset = (g) => !g.follow && PRESETS.some((p) => p.name === g.name);

/** 需要写进配置的策略组：规则用到的、它们的成员引用到的，以及用户新加的。
 *  used 表示规则直接用到，不能删除；follow 表示跟随默认设置。 */
export function resolveGroups({ items, tail, final, groups, defaults }) {
  const main = mainGroup(final);
  const own = new Map(groups.filter((g) => !g.follow).map((g) => [g.name, g]));
  const first = new Map(groups.filter((g) => g.follow).map((g) => [g.name, g.first]));
  const used = new Set([...items.map((x) => x.policy.trim()), ...(tail ? [final.trim()] : [])].filter((p) => p && !BUILTIN.has(p)));
  const build = (name) => {
    if (own.has(name)) return own.get(name);
    if (name === main) return { name, type: "select", members: [], all: true, filter: "" };
    const base = defaults || DEFAULTS;
    const members = [...new Set(base.members.map((m) => (m === MAIN ? main : m)))].filter((m) => m !== name);
    return { ...base, name, members: toFirst(members, first.get(name)), follow: true };
  };
  const out = new Map();
  const visit = (name) => {
    if (out.has(name) || BUILTIN.has(name)) return;
    if (!own.has(name) && !used.has(name) && name !== main) return; // 不是策略组，当作节点名
    const g = build(name);
    out.set(name, { ...g, used: used.has(name) });
    g.members.forEach(visit);
  };
  for (const name of [...used, ...own.keys()]) visit(name);
  // 主策略组最前，然后是节点组（自己新加的、预设的），最后是规则用到的组；同一类按出现的先后
  const place = (g) => (g.name === main ? 0 : isPreset(g) ? 2 : g.used ? 3 : 1);
  return [...out.values()].sort((a, b) => place(a) - place(b));
}

/** 把某个成员排到第一个。跟随默认设置的组仍然跟随。返回新的 groups。 */
export function setFirst(groups, g, first) {
  const next = g.follow ? { name: g.name, follow: true, first }
    : { name: g.name, type: g.type, members: toFirst(g.members, first), all: g.all, filter: g.filter };
  return [...groups.filter((x) => x.name !== g.name), next];
}

/** 早期版本的默认设置把 DIRECT 排在最后，保存过的换成现在的顺序；自己调整过的不动。 */
export function directFirst(defaults) {
  const members = defaults?.members;
  return members?.[0] === MAIN && members.at(-1) === "DIRECT" ? { ...defaults, members: ["DIRECT", ...members.slice(0, -1)] } : defaults;
}

/** 把 name 加进成员：按加入的先后排，放在后面的 DIRECT、REJECT 之前；排在第一个的是默认选项，不动。 */
export function insertMember(members, name) {
  const i = members.findIndex((m, k) => k && BUILTIN.has(m));
  return i < 0 ? [...members, name] : [...members.slice(0, i), name, ...members.slice(i)];
}

/** 添加一个组，同时放进默认设置和主策略组，所有组都能选到它。 */
export function addToAll(state, group) {
  const name = mainGroup(state.final);
  const main = resolveGroups({ ...state, tail: true, final: name }).find((g) => g.name === name);
  const { used, follow, ...rest } = main;
  const defaults = state.defaults || DEFAULTS;
  return {
    groups: [...state.groups.filter((g) => g.name !== main.name && g.name !== group.name), { ...rest, members: insertMember(rest.members, group.name) }, group],
    defaults: { ...defaults, members: insertMember(defaults.members, group.name) },
  };
}

/** 删除一个组以及其他地方对它的引用。 */
export function removeGroup({ groups, defaults }, name) {
  const drop = (members) => members.filter((m) => m !== name);
  const left = defaults && { ...defaults, members: drop(defaults.members) };
  return {
    groups: groups.filter((g) => g.name !== name && !(g.follow && g.first === name)).map((g) => (g.follow ? g : { ...g, members: drop(g.members) })),
    defaults: left && (left.members.length || left.all) ? left : null,
  };
}

/** 组成员里既不是策略组也不是内置策略的名字，即需要用户自己有的节点。 */
export function nodeNames(groups) {
  const names = new Set(groups.map((g) => g.name));
  return [...new Set(groups.flatMap((g) => g.members))].filter((m) => !names.has(m) && !BUILTIN.has(m));
}

export function groupErrors(groups) {
  const out = [];
  const map = new Map(groups.map((g) => [g.name, g]));
  for (const g of groups) {
    if (!g.members.length && !g.all) out.push(`「${g.name}」没有成员`);
    if (g.all && /[,"\n]/.test(g.filter)) out.push(`「${g.name}」的节点筛选不能包含逗号或引号`);
    const seen = new Set();
    const todo = [...g.members];
    while (todo.length) {
      const m = todo.pop();
      if (m === g.name) { out.push(`「${g.name}」经过成员又引用了自己`); break; }
      if (!seen.has(m)) { seen.add(m); todo.push(...(map.get(m)?.members || [])); }
    }
  }
  return out;
}

/** 改组名，同时更新规则、其余流量和其他组里的引用。返回要合并进状态的字段。 */
export function renameGroup({ items, final, groups, defaults }, from, to) {
  const swap = (x) => (x.trim() === from ? to : x);
  return {
    items: items.map((x) => ({ ...x, policy: swap(x.policy) })),
    final: swap(final),
    groups: groups.map((g) => (g.follow ? { ...g, name: swap(g.name), first: swap(g.first) } : { ...g, name: swap(g.name), members: g.members.map(swap) })),
    defaults: defaults && { ...defaults, members: defaults.members.map(swap) },
  };
}

// ---- 域名查询 ----

/** 从输入里取出域名，可以是网址；不是域名时返回空。 */
export function parseHost(input) {
  try {
    const { hostname } = new URL(/^[a-z][a-z0-9+.-]*:\/\//i.test(input.trim()) ? input.trim() : `http://${input.trim()}`);
    const host = hostname.replace(/\.$/, "");
    return /^(\d+\.){3}\d+$/.test(host) || !/^[a-z0-9_-]+(\.[a-z0-9_-]+)*$/.test(host) ? "" : host;
  } catch { return ""; }
}

/** 规则里匹配 host 的条目，没有时返回 null。list 是 {domain, suffix, keyword}，前两个可以是 Set。 */
export function matchList(host, { domain, suffix, keyword }) {
  if (domain.has(host)) return { type: "DOMAIN", value: host };
  const parts = host.split(".");
  for (let i = 0; i < parts.length; i++) {
    const s = parts.slice(i).join(".");
    if (suffix.has(s)) return { type: "DOMAIN-SUFFIX", value: s };
  }
  const k = keyword.find((x) => host.includes(x));
  return k ? { type: "DOMAIN-KEYWORD", value: k } : null;
}

/** 按当前配置的顺序，host 会命中哪条。matches 是 Map（规则 id → matchList 的结果）。 */
/** 收录了含有 q 的条目：总数，以及最相关的几条（某一级以 q 开头的在前，其次短的在前）。 */
export function searchList(q, { domain, suffix, keyword }, limit = 4) {
  const top = [];
  let count = 0;
  const visit = (value) => {
    const i = value.indexOf(q);
    if (i < 0) return;
    count++;
    const rank = (i === 0 || value[i - 1] === "." ? 0 : 1000) + value.length;
    if (top.length === limit && rank >= top[limit - 1].rank) return;
    if (top.some((x) => x.value === value)) return;
    top.push({ value, rank });
    top.sort((a, b) => a.rank - b.rank);
    top.length = Math.min(top.length, limit);
  };
  suffix.forEach(visit);
  domain.forEach(visit);
  keyword.forEach(visit);
  return { count, top: top.map((x) => x.value) };
}
export function firstMatch(items, matches, rules, { tool, format }) {
  const split = tool === "mihomo" && format === "split"; // 分开的格式不含关键词规则
  return items.find((x) => matches.has(x.id) && !(split && !rules.get(x.id).large && matches.get(x.id).type === "DOMAIN-KEYWORD"));
}

// YAML 普通标量里不能出现的写法才加引号
const yaml = (s) => (/: |:$| #|^[\s'"&*!|>%@`{}[\]#?-]|\s$/.test(s) ? `'${s.replaceAll("'", "''")}'` : s);

// 单独成值的名字：除了常见写法一律加引号，避免被当成数字、布尔值
const yamlName = (s) => (/^(?!(?:true|false|yes|no|on|off|null|y|n)$)[A-Za-z][\w .-]*$/i.test(s) && !/\s$/.test(s) ? s : `'${s.replaceAll("'", "''")}'`);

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

function groupBlock(groups, tool) {
  if (tool === "surge") {
    return { title: "[Proxy Group]", section: true, text: groups.map((g) => `${g.name} = ${[g.type, ...g.members,
      ...(g.all ? ["include-all-proxies=true", ...(g.filter ? [`policy-regex-filter=${g.filter}`] : [])] : [])].join(", ")}`).join("\n") };
  }
  return { title: "proxy-groups", text: ["proxy-groups:", ...groups.flatMap((g) => [
    `  - name: ${yamlName(g.name)}`, `    type: ${g.type}`,
    ...(g.members.length ? ["    proxies:", ...g.members.map((m) => `      - ${yamlName(m)}`)] : []),
    ...(g.all ? ["    include-all: true", ...(g.filter ? [`    filter: '${g.filter.replaceAll("'", "''")}'`] : [])] : []),
    ...(g.type === "select" ? [] : ["    url: https://www.gstatic.com/generate_204", "    interval: 300"]),
  ])].join("\n") };
}

/** 返回 [{title, text}]，每段可以单独复制。Surge 的段名只在 title 里（section 为 true），用户的配置里通常已有这些段。base 是 {site: 域名} 或 {url: 前缀}；groups 是 resolveGroups 的结果，不生成时不传。 */
export function generate(items, rules, { tool, base, format, tail, final, groups }) {
  const head = groups?.length ? [groupBlock(groups, tool)] : [];
  if (tool === "surge") {
    const lines = items.map(({ id, policy }) => {
      const rule = rules.get(id);
      const [file, kind] = rule.files.surge[0];
      return `${kind},${url(base, "surge", id, file)},${policy.trim()}`;
    });
    if (tail) lines.push("GEOIP,CN,DIRECT", `FINAL,${final.trim()}`);
    return [...head, { title: "[Rule]", section: true, text: lines.join("\n") }];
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
  return [...head, { title: "rule-providers", text: providers.join("\n") }, { title: "rules", text: list.join("\n") }];
}
