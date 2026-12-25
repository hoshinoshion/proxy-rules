// 规则列表页的搜索与分类筛选，状态写进网址，返回时保留
const q = document.getElementById("q");
const chips = [...document.querySelectorAll(".chip")];
const groups = [...document.querySelectorAll(".group")];
const params = new URLSearchParams(location.search);
q.value = params.get("q") || "";
let cat = chips.some((c) => c.dataset.cat === params.get("cat")) ? params.get("cat") : "";

function apply() {
  const words = q.value.toLowerCase().split(/\s+/).filter(Boolean);
  let any = false;
  for (const g of groups) {
    let shown = false;
    for (const li of g.querySelectorAll(".rule")) {
      const text = `${li.dataset.search} ${g.dataset.cat.toLowerCase()}`;
      li.hidden = !words.every((w) => text.includes(w));
      shown ||= !li.hidden;
    }
    g.hidden = !shown || (cat !== "" && g.dataset.cat !== cat);
    any ||= !g.hidden;
  }
  for (const c of chips) c.setAttribute("aria-pressed", c.dataset.cat === cat);
  document.getElementById("none").hidden = any;
  const p = new URLSearchParams();
  if (q.value) p.set("q", q.value);
  if (cat) p.set("cat", cat);
  history.replaceState(null, "", p.size ? `?${p}` : location.pathname);
}
q.addEventListener("input", apply);
for (const c of chips) c.addEventListener("click", () => { cat = c.dataset.cat; apply(); });
if (q.value || cat) apply();
