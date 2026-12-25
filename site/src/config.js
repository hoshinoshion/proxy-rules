// 配置生成页
import { copy, load, loadData, save, toast } from "/app.js";
import { defaultPolicy, findIssues, findRedundant, generate, insertItem, policyError, sortItems } from "/core.js";

const $ = (id) => document.getElementById(id);
const h = (tag, props = {}, ...kids) => {
  const { dataset, ...rest } = props;
  const el = Object.assign(document.createElement(tag), rest);
  Object.assign(el.dataset, dataset);
  el.append(...kids);
  return el;
};

let data;
const state = load();
const commit = () => { save(state); renderChecks(); renderResult(); };
const name = (id) => data.map.get(id).name;

function setItems(items) {
  state.items = items;
  renderList();
  syncPicker();
  commit();
}

function renderPicker() {
  const groups = new Map();
  for (const r of data.rules) groups.set(r.category, [...(groups.get(r.category) || []), r]);
  for (const [cat, rules] of groups) {
    const picked = h("b");
    $("picker").append(h("details", {}, h("summary", {}, h("span", { textContent: cat }), picked, h("small", { textContent: rules.length })), ...rules.map((r) => {
      const box = h("input", { type: "checkbox", value: r.id });
      box.addEventListener("change", () => setItems(box.checked
        ? insertItem(state.items, { id: r.id, policy: defaultPolicy(r) }, data.map, data.order)
        : state.items.filter((x) => x.id !== r.id)));
      return h("label", { title: r.summary, dataset: { search: `${r.id} ${r.name} ${r.target} ${r.summary} ${cat}`.toLowerCase() } },
        box, h("span", { textContent: r.name }), ...(r.collection ? [h("span", { className: "tag", textContent: "合集" })] : []));
    })));
  }
  const none = h("p", { className: "empty", textContent: "没有符合的规则。", hidden: true });
  $("picker").append(none);
  let searching = false;
  $("pq").addEventListener("input", () => {
    const words = $("pq").value.toLowerCase().split(/\s+/).filter(Boolean);
    const groups = [...$("picker").querySelectorAll("details")];
    if (words.length && !searching) for (const g of groups) g.dataset.open = g.open;
    for (const g of groups) {
      let any = false;
      for (const l of g.querySelectorAll("label")) { l.hidden = !words.every((w) => l.dataset.search.includes(w)); any ||= !l.hidden; }
      g.hidden = !any;
      if (words.length) g.open = true; // 搜索时展开，清空后恢复原来的展开状态
      else if (searching) g.open = g.dataset.open === "true";
    }
    none.hidden = groups.some((g) => !g.hidden);
    searching = words.length > 0;
  });
  syncPicker();
}

function syncPicker() {
  const ids = new Set(state.items.map((x) => x.id));
  for (const g of $("picker").querySelectorAll("details")) {
    let n = 0;
    for (const box of g.querySelectorAll("input")) { box.checked = ids.has(box.value); n += box.checked; }
    g.querySelector("b").textContent = n ? `已选 ${n}` : "";
  }
}

function move(from, to) {
  const items = [...state.items];
  items.splice(to, 0, ...items.splice(from, 1));
  setItems(items);
}

function renderList() {
  $("list").replaceChildren(...state.items.map((item, i) => {
    const n = name(item.id);
    const policy = h("input", { value: item.policy, autocomplete: "off", ariaLabel: `${n} 的策略`, className: "policy" });
    policy.setAttribute("list", "policies");
    const mark = () => { policy.dataset.kind = { DIRECT: "direct", REJECT: "reject" }[item.policy.trim()] || "proxy"; };
    mark();
    policy.addEventListener("input", () => { item.policy = policy.value; mark(); commit(); });
    const btn = (label, text, to) => {
      const el = h("button", { type: "button", className: "icon", textContent: text, ariaLabel: `${label} ${n}`, title: label, disabled: to < 0 || to >= state.items.length });
      el.addEventListener("click", () => {
        move(i, to);
        const row = $("list").children[to];
        (row.querySelector(`[title="${label}"]:not(:disabled)`) || row.querySelector(".icon:not(:disabled)")).focus();
      });
      return el;
    };
    const del = h("button", { type: "button", className: "icon", textContent: "×", ariaLabel: `移除 ${n}`, title: "移除" });
    del.addEventListener("click", () => setItems(state.items.filter((x) => x !== item)));
    const grip = h("span", { className: "grip", ariaHidden: "true", title: "拖动排序" });
    grip.addEventListener("pointerdown", (e) => drag(e, i));
    return h("li", { dataset: { id: item.id } }, grip, h("a", { href: `/rules/${item.id}/`, textContent: n }), policy,
      h("span", { className: "row-tools" }, btn("上移", "↑", i - 1), btn("下移", "↓", i + 1), del));
  }));
  const empty = !state.items.length;
  $("blank").hidden = !empty;
  $("bulk").hidden = $("sort").hidden = $("clear").hidden = empty;
  renderPolicies();
}

function renderPolicies() {
  const names = new Set(["PROXY", "DIRECT", "REJECT", ...state.items.map((x) => x.policy.trim())]);
  $("policies").replaceChildren(...[...names].filter(Boolean).map((value) => h("option", { value })));
}

// 拖动时只显示插入位置，松手后才改顺序
function drag(e, from) {
  if (e.button) return;
  e.preventDefault();
  const rows = [...$("list").children];
  let to = from;
  let y = e.clientY;
  rows[from].classList.add("dragging");
  const update = () => {
    const edge = 60;
    if (y < edge) scrollBy(0, -12);
    else if (y > innerHeight - edge) scrollBy(0, 12);
    const slot = rows.filter((r) => { const b = r.getBoundingClientRect(); return y > b.top + b.height / 2; }).length;
    to = slot > from ? slot - 1 : slot;
    rows.forEach((r, i) => {
      r.classList.toggle("drop-before", to !== from && i === slot);
      r.classList.toggle("drop-after", to !== from && slot === rows.length && i === rows.length - 1);
    });
    frame = requestAnimationFrame(update);
  };
  let frame = requestAnimationFrame(update);
  const onMove = (ev) => { if (ev.pointerId === e.pointerId) y = ev.clientY; };
  const end = (ev) => {
    if (ev.pointerId !== e.pointerId) return;
    cancelAnimationFrame(frame);
    removeEventListener("pointermove", onMove);
    removeEventListener("pointerup", end);
    removeEventListener("pointercancel", end);
    rows.forEach((r) => r.classList.remove("dragging", "drop-before", "drop-after"));
    if (ev.type === "pointerup" && to !== from) move(from, to);
  };
  addEventListener("pointermove", onMove);
  addEventListener("pointerup", end);
  addEventListener("pointercancel", end);
}

function renderChecks() {
  const issues = findIssues(state.items, data.map, data.order);
  const redundant = findRedundant(state.items, data.map, data.order);
  const bad = new Set(issues.flatMap((x) => [x.before]));
  for (const li of $("list").children) li.classList.toggle("bad", bad.has(li.dataset.id));
  const out = [];
  if (issues.length) {
    const fix = h("button", { type: "button", className: "btn small primary", textContent: "一键修正" });
    fix.addEventListener("click", () => { setItems(sortItems(state.items, data.map, data.order)); toast("已修正顺序"); $("sort").focus(); });
    out.push(h("div", { className: "note warn" }, h("div", { className: "head" }, h("strong", { textContent: `${issues.length} 处顺序有问题` }), fix),
      h("ul", {}, ...issues.map((x) => h("li", { textContent: `「${name(x.before)}」要写在「${name(x.after)}」之前：${x.why}。` })))));
  }
  if (redundant.length) {
    const drop = h("button", { type: "button", className: "btn small", textContent: "全部移除" });
    drop.addEventListener("click", () => setItems(state.items.filter((x) => !redundant.some((r) => r.id === x.id))));
    out.push(h("div", { className: "note" }, h("div", { className: "head" }, h("strong", { textContent: `${redundant.length} 个规则可以省略` }), drop),
      h("ul", {}, ...redundant.map((x) => h("li", { textContent: `${name(x.id)}：已包含在「${name(x.parent)}」里，策略也相同。` })))));
  }
  $("issues").replaceChildren(...out);
}

function renderResult() {
  for (const b of document.querySelectorAll("[data-tool]")) b.setAttribute("aria-pressed", b.dataset.tool === state.tool);
  $("fmt-wrap").hidden = state.tool !== "mihomo";
  $("final-wrap").hidden = !state.tail;
  if (!state.items.length) return $("result").replaceChildren(h("p", { className: "empty", textContent: "选择规则后，这里会显示配置。" }));
  const errors = state.items.map((x) => [name(x.id), policyError(x.policy)]);
  if (state.tail) errors.push(["其余流量", policyError(state.final)]);
  const bad = errors.filter(([, e]) => e);
  if (bad.length) return $("result").replaceChildren(h("div", { className: "note warn" }, h("ul", {}, ...bad.map(([n, e]) => h("li", { textContent: `${n}：${e}。` })))));

  const base = state.base === "site" ? { site: location.origin } : { url: data.bases[state.base] };
  const blocks = generate(state.items, data.map, { ...state, base });
  const all = h("button", { type: "button", className: "btn primary wide", textContent: "复制全部配置" });
  all.addEventListener("click", () => copy(`${blocks.map((b) => b.text).join("\n\n")}\n`, "已复制配置"));
  const out = [all];
  const groups = [...new Set([...state.items.map((x) => x.policy.trim()), ...(state.tail ? [state.final.trim()] : [])])].filter((p) => !["DIRECT", "REJECT"].includes(p));
  if (groups.length) out.push(h("p", { className: "hint", textContent: `配置里需要有这些策略组或节点：${groups.join("、")}` }));
  const lost = state.tool === "mihomo" && state.format === "split" ? state.items.filter((x) => data.map.get(x.id).lost.length) : [];
  if (lost.length) out.push(h("p", { className: "hint", textContent: `分开的格式不含关键词和进程规则，这些规则会少掉一部分内容：${lost.map((x) => name(x.id)).join("、")}` }));
  for (const b of blocks) {
    const btn = h("button", { type: "button", className: "btn small", textContent: "复制" });
    btn.addEventListener("click", () => copy(b.text, `已复制 ${b.title}`));
    out.push(h("div", { className: "code" }, btn, h("pre", { tabIndex: 0, ariaLabel: b.title }, h("code", { textContent: b.text }))));
  }
  $("result").replaceChildren(...out);
}

try {
  data = await loadData();
  const known = state.items.filter((x) => data.map.has(x.id));
  if (known.length < state.items.length) toast("部分已选规则已改名或删除，已从列表移除");
  // 早期版本默认用中文规则名作策略组名，换成现在的英文名
  state.items = known.map((x) => (x.policy === data.map.get(x.id).name ? { ...x, policy: defaultPolicy(data.map.get(x.id)) } : x));
  renderPicker();
  renderList();
  for (const id of ["base", "format", "final"]) {
    $(id).value = state[id];
    if (!$(id).value && id !== "final") $(id).selectedIndex = 0, state[id] = $(id).value;
    $(id).addEventListener("input", () => { state[id] = $(id).value; commit(); });
  }
  $("tail").checked = state.tail;
  $("tail").addEventListener("change", () => { state.tail = $("tail").checked; commit(); });
  for (const b of document.querySelectorAll("[data-tool]")) b.addEventListener("click", () => { state.tool = b.dataset.tool; commit(); });
  $("list").addEventListener("change", renderPolicies);
  $("sort").addEventListener("click", () => { setItems(sortItems(state.items, data.map, data.order)); toast("已按推荐顺序排列"); });
  $("clear").addEventListener("click", () => { if (state.items.length) setItems([]); });
  $("bulk-go").addEventListener("click", () => {
    const policy = $("bulk-policy").value;
    if (policyError(policy)) return toast(policyError(policy));
    setItems(state.items.map((x) => (data.map.get(x.id).policy ? x : { ...x, policy })));
  });
  commit();
  $("gen").hidden = false;
} catch (e) {
  console.error(e);
  $("gen").replaceWith(h("p", { className: "empty", textContent: "规则数据加载失败，请刷新重试。" }));
}
