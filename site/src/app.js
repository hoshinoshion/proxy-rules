// 所有页面共用：复制、加入配置、把示例里的 GitHub raw 链接换成本站链接
import { defaultPolicy, insertItem } from "/core.js";

const KEY = "proxy-rules";
let dataPromise;
export const loadData = () => (dataPromise ??= fetch("/data.json").then((r) => {
  if (!r.ok) throw new Error(`HTTP ${r.status}`);
  return r.json();
}).then((d) => ({ ...d, map: new Map(d.rules.map((r) => [r.id, r])) })).catch((e) => { dataPromise = undefined; throw e; }));

export function load() {
  let s = {};
  try { s = JSON.parse(localStorage.getItem(KEY)) || {}; } catch { /* 数据损坏或禁用了存储，当作没有 */ }
  const items = Array.isArray(s.items) ? s.items.filter((x) => typeof x?.id === "string" && typeof x?.policy === "string") : [];
  return { tool: "mihomo", base: "site", format: "classical", tail: false, final: "PROXY", withGroups: false, defaults: null, ...s, items, groups: Array.isArray(s.groups) ? s.groups : [] };
}
export function save(state) {
  try { localStorage.setItem(KEY, JSON.stringify(state)); } catch { /* 禁用了存储，只在本页有效 */ }
  showPicked(state.items);
}

// 外观：自动（跟随系统）→ 浅色 → 深色
const THEMES = { auto: "自动", light: "浅色", dark: "深色" };
const themeButton = document.getElementById("theme");
function showTheme() {
  const now = document.documentElement.dataset.theme || "auto";
  themeButton.dataset.now = now;
  themeButton.title = `外观：${THEMES[now]}`;
  themeButton.setAttribute("aria-label", themeButton.title);
  const metas = [...document.querySelectorAll("meta[name=theme-color]")];
  for (const m of metas) m.dataset.own ??= m.content;
  metas.forEach((m, i) => { m.content = (metas[{ auto: i, light: 0, dark: 1 }[now]]).dataset.own; });
}
themeButton.addEventListener("click", () => {
  const names = Object.keys(THEMES);
  const next = names[(names.indexOf(themeButton.dataset.now) + 1) % names.length];
  if (next === "auto") delete document.documentElement.dataset.theme;
  else document.documentElement.dataset.theme = next;
  try { if (next === "auto") localStorage.removeItem("theme"); else localStorage.setItem("theme", next); } catch { /* 禁用了存储，只在本页有效 */ }
  showTheme();
  toast(`外观：${THEMES[next]}`);
});
showTheme();

let timer;
export function toast(text) {
  const el = document.getElementById("toast");
  el.textContent = text;
  el.classList.add("on");
  clearTimeout(timer);
  timer = setTimeout(() => el.classList.remove("on"), 2200);
}
export async function copy(text, done = "已复制") {
  try {
    await navigator.clipboard.writeText(text);
  } catch { // 非 HTTPS 或浏览器不允许时的退路
    const t = document.createElement("textarea");
    t.value = text;
    t.className = "offscreen";
    document.body.append(t);
    t.select();
    const ok = document.execCommand("copy");
    t.remove();
    if (!ok) return toast("复制失败，请手动选择文本复制");
  }
  toast(done);
  return true;
}
/** 复制成功后，图标短暂变成对勾。 */
async function copyFrom(button, text, done) {
  if (!await copy(text, done)) return;
  button.classList.add("done");
  setTimeout(() => button.classList.remove("done"), 1400);
}

function showPicked(items) {
  const ids = new Set(items.map((x) => x.id));
  for (const el of document.querySelectorAll("[data-picked]")) { el.hidden = !ids.size; el.textContent = ids.size; }
  for (const el of document.querySelectorAll("[data-add]")) {
    const on = ids.has(el.dataset.add);
    el.setAttribute("aria-pressed", on);
    if ("icon" in el.dataset) el.title = on ? "从配置移除" : "加入配置";
    else el.textContent = on ? "已加入" : "short" in el.dataset ? "加入" : "加入配置";
  }
}

const RAW = /https:\/\/raw\.githubusercontent\.com\/hoshinoshion\/proxy-rules\/main\/rules\/(mihomo|surge)\/[a-z0-9-]+\//g;
for (const el of document.querySelectorAll(".code code")) el.textContent = el.textContent.replace(RAW, `${location.origin}/$1/`);

for (const el of document.querySelectorAll("time[datetime]")) {
  const d = new Date(el.dateTime);
  const pad = (n) => String(n).padStart(2, "0");
  el.textContent = `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
}

document.addEventListener("click", async (e) => {
  const el = e.target.closest("button");
  if (!el) return;
  if (el.dataset.copyPath) copyFrom(el, location.origin + el.dataset.copyPath, "已复制链接");
  else if ("copyRule" in el.dataset) {
    const { tool } = load();
    copyFrom(el, location.origin + el.dataset[tool], `已复制 ${tool === "surge" ? "Surge" : "mihomo"} 链接`);
  } else if ("copyCode" in el.dataset) copy(el.parentElement.querySelector("code").textContent);
  else if (el.dataset.add) {
    const id = el.dataset.add;
    let data;
    try { data = await loadData(); } catch { return toast("加载失败，请重试"); }
    // 等数据加载完再读取已选规则：首次加载较慢时连续点几个规则，先读会互相覆盖
    const state = load();
    const { map, order } = data;
    const items = state.items.filter((x) => map.has(x.id));
    state.items = items.some((x) => x.id === id)
      ? items.filter((x) => x.id !== id)
      : insertItem(items, { id, policy: defaultPolicy(map.get(id)) }, map, order);
    save(state);
    dispatchEvent(new Event("picked"));
  }
});
export const refreshPicked = () => showPicked(load().items);
showPicked(load().items);
addEventListener("pageshow", (e) => e.persisted && showPicked(load().items));
