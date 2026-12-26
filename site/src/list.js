// 规则列表页：搜索、分类筛选（写进网址，返回时保留）、长分类先收起、选择复制哪个工具的链接
import { load, save } from "/app.js";
import { parseHost } from "/core.js";

const q = document.getElementById("q");
const chips = [...document.querySelectorAll(".chip")];
const groups = [...document.querySelectorAll(".group")].map((el) => ({
  el, cat: el.dataset.cat, items: [...el.querySelectorAll(".rule")], more: el.querySelector(".more"), open: false,
}));
const narrow = matchMedia("(max-width: 760px)");
const params = new URLSearchParams(location.search);
q.value = params.get("q") || "";
let cat = chips.some((c) => c.dataset.cat === params.get("cat")) ? params.get("cat") : "";

function apply() {
  const words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
  const limit = narrow.matches ? 5 : 12;
  let any = false;
  for (const g of groups) {
    const hits = g.items.filter((li) => words.every((w) => `${li.dataset.search} ${g.cat.toLowerCase()}`.includes(w)));
    // 只在浏览全部时收起；只多出两三个的不值得收起
    const fold = !words.length && !cat && hits.length > limit + 3;
    const shown = new Set(fold && !g.open ? hits.slice(0, limit) : hits);
    for (const li of g.items) li.hidden = !shown.has(li);
    g.more.hidden = !fold;
    g.more.textContent = g.open ? "收起" : `还有 ${hits.length - limit} 个`;
    g.more.setAttribute("aria-expanded", g.open);
    g.el.hidden = !hits.length || (cat !== "" && g.cat !== cat);
    any ||= !g.el.hidden;
  }
  for (const c of chips) c.setAttribute("aria-pressed", c.dataset.cat === cat);
  document.getElementById("none").hidden = any;
  // 搜的像是域名时，引导到域名查询
  const host = /\.[a-z]{2,}/i.test(q.value) ? parseHost(q.value) : "";
  const tip = document.getElementById("to-lookup");
  tip.hidden = !host;
  tip.querySelector("a").href = `/lookup/?d=${encodeURIComponent(host)}`;
  tip.querySelector("a").textContent = `查询 ${host}`;
  const p = new URLSearchParams();
  if (q.value) p.set("q", q.value);
  if (cat) p.set("cat", cat);
  history.replaceState(null, "", p.size ? `?${p}` : location.pathname);
}

for (const g of groups) {
  g.more.addEventListener("click", () => {
    g.open = !g.open;
    apply();
    if (!g.open) g.el.scrollIntoView({ block: "nearest" });
  });
}
q.addEventListener("input", apply);
addEventListener("keydown", (e) => { // 按 / 开始搜索
  if (e.key !== "/" || e.ctrlKey || e.metaKey || e.altKey || e.target.closest("input, select, textarea")) return;
  e.preventDefault();
  q.focus();
});
narrow.addEventListener("change", apply);
for (const c of chips) {
  c.addEventListener("click", () => {
    cat = c.dataset.cat;
    apply();
    const list = document.querySelector(".list");
    if (list.getBoundingClientRect().top < 0) list.scrollIntoView();
  });
}
apply();
// 首屏图形里的分类：筛选并滚动到列表
const toRules = (behavior) => document.getElementById("rules").scrollIntoView({ behavior });
for (const a of document.querySelectorAll("[data-go]")) {
  a.addEventListener("click", (e) => {
    e.preventDefault();
    cat = a.dataset.go;
    q.value = "";
    apply();
    showChip();
    toRules(matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth");
  });
}
if (q.value || cat) toRules("auto");
const row = document.querySelector(".chips"); // 手机上分类横向排列，让选中的露出来
const showChip = () => { const c = chips.find((x) => x.dataset.cat === cat); row.scrollLeft = c.offsetLeft - row.offsetLeft - 60; };
showChip();

const tools = [...document.querySelectorAll("[data-tool]")];
const showTool = () => { for (const b of tools) b.setAttribute("aria-pressed", b.dataset.tool === load().tool); };
for (const b of tools) b.addEventListener("click", () => { save({ ...load(), tool: b.dataset.tool }); showTool(); });
showTool();
