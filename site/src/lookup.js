// 域名查询页：哪些规则匹配这个域名，按当前配置走哪个策略
import { load, loadData, refreshPicked } from "/app.js";
import { defaultPolicy, firstMatch, matchList, parseHost, sortItems } from "/core.js";

const $ = (id) => document.getElementById(id);
const h = (tag, props = {}, ...kids) => { const el = Object.assign(document.createElement(tag), props); el.append(...kids); return el; };
const get = async (path, type) => {
  const r = await fetch(path);
  if (!r.ok) throw new Error(`${path}: HTTP ${r.status}`);
  return r[type]();
};

let listsPromise;
/** 每个规则的域名。十几万条的地区规则直接读订阅文件，第一次查询时才下载。 */
const loadLists = () => (listsPromise ??= (async () => {
  const { small, large } = await get("/lookup.json", "json");
  const out = new Map(Object.entries(small).map(([id, [domain, suffix, keyword]]) => [id, { domain: new Set(domain), suffix: new Set(suffix), keyword }]));
  await Promise.all(large.map(async ([id, path]) => {
    const list = { domain: new Set(), suffix: new Set(), keyword: [] };
    for (const line of (await get(path, "text")).split("\n")) {
      if (line.startsWith("+.")) list.suffix.add(line.slice(2));
      else if (line && !line.startsWith("#")) list.domain.add(line);
    }
    out.set(id, list);
  }));
  return out;
})().catch((e) => { listsPromise = undefined; throw e; }));

const link = (r) => h("a", { href: `/rules/${r.id}/`, textContent: r.name });
let latest = 0;

async function run() {
  const seq = ++latest;
  const input = $("d").value;
  if (!input.trim()) return $("found").replaceChildren();
  const host = parseHost(input);
  history.replaceState(null, "", `?d=${encodeURIComponent(host || input)}`);
  if (!host) return $("found").replaceChildren(h("p", { className: "empty", textContent: "请输入域名或网址，不支持 IP" }));
  $("found").replaceChildren(h("p", { className: "empty", textContent: "查询中…" }));
  try {
    const [data, lists] = await Promise.all([loadData(), loadLists()]);
    if (seq !== latest) return;
    show(host, data, lists);
  } catch (e) {
    console.error(e);
    if (seq === latest) $("found").replaceChildren(h("p", { className: "empty", textContent: "加载失败，请重试" }));
  }
}

function show(host, { rules, map, order }, lists) {
  const matches = new Map(rules.flatMap((r) => { const m = matchList(host, lists.get(r.id)); return m ? [[r.id, m]] : []; }));
  const state = load();
  const items = state.items.filter((x) => map.has(x.id));
  const entry = (m) => h("code", { textContent: `${m.type},${m.value}` });

  const mine = h("div", { className: "verdict" });
  const hit = firstMatch(items, matches, map, state);
  if (hit) {
    mine.append(h("div", {}, h("small", { textContent: "域名" }), h("b", { textContent: host })),
      h("div", {}, h("small", {}, "走策略，由「", link(map.get(hit.id)), "」匹配"), h("b", { textContent: hit.policy })));
  } else {
    mine.classList.add("note");
    if (!items.length) mine.append(h("a", { href: "/config/", textContent: "选好规则" }), "后，这里显示它走哪个策略");
    else mine.append(state.tail ? `你的配置里没有匹配的规则：国内 IP 走 DIRECT，其余走 ${state.final}` : "你的配置里没有匹配的规则");
  }
  const out = [h("section", {}, h("h2", { textContent: "你的配置" }), mine)];

  const sorted = sortItems(rules.filter((r) => matches.has(r.id)).map((r) => ({ id: r.id, policy: defaultPolicy(r) })), map, order).map((x) => map.get(x.id));
  const list = h("section", {}, h("h2", { textContent: "匹配的规则" }));
  list.append(sorted.length
    ? h("ul", { className: "matches" }, ...sorted.map((r) => {
      const add = h("button", { type: "button", className: "btn small add" });
      add.dataset.add = r.id;
      return h("li", {}, h("div", {}, link(r), ...(r.collection ? [h("span", { className: "tag", textContent: "合集" })] : []), h("small", { textContent: r.category })), entry(matches.get(r.id)), add);
    }))
    : h("p", { className: "empty", textContent: "没有匹配的规则" }));
  if (sorted.length > 1) list.append(h("p", { className: "hint", textContent: "同时使用时，靠前的生效" }));
  out.push(list);
  $("found").replaceChildren(...out);
  refreshPicked();
}

$("lookup").addEventListener("submit", (e) => { e.preventDefault(); run(); });
$("d").value = new URLSearchParams(location.search).get("d") || "";
if ($("d").value) run();
else $("d").focus();
// 在结果里加入或移除规则后，重新计算走哪个策略
addEventListener("picked", () => { if ($("found").childElementCount) run(); });
