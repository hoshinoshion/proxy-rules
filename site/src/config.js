// 配置生成页
import { copy, load, loadData, save, toast } from "/app.js";
import { BUILTIN, GROUP_TYPES, defaultPolicy, findIssues, findRedundant, generate, groupErrors, insertItem, nodeNames, policyError, renameGroup, resolveGroups, sortItems } from "/core.js";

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
const commit = () => { save(state); $("notice").replaceChildren(); renderChecks(); renderGroups(); renderResult(); };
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
  const names = new Set(["PROXY", "DIRECT", "REJECT", ...state.items.map((x) => x.policy.trim()), ...state.groups.map((g) => g.name)]);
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

// ---- 策略组 ----
const openGroups = new Set();

/** 修改一个策略组；没改过的组先按默认值存下来。 */
function editGroup(g, change) {
  const { used, ...rest } = { ...g, ...change };
  const i = state.groups.findIndex((x) => x.name === g.name);
  if (i < 0) state.groups.push(rest);
  else state.groups[i] = rest;
  commit();
}

function renderGroups() {
  $("with-groups").checked = state.withGroups;
  $("groups").hidden = $("to-groups").hidden = !state.withGroups || !state.items.length;
  if ($("groups").hidden) return;
  const focus = document.activeElement?.dataset?.focus;
  const groups = resolveGroups(state);
  const names = groups.map((g) => g.name);
  const add = h("button", { type: "button", className: "btn small", textContent: "新增策略组" });
  add.addEventListener("click", () => {
    let n = 1;
    while (names.includes(`Group ${n}`)) n++;
    openGroups.add(`Group ${n}`);
    state.groups.push({ name: `Group ${n}`, type: "url-test", members: [], all: true, filter: "" });
    commit();
    $("group-list").querySelector(`[data-focus="name:Group ${n}"]`).select();
  });
  $("group-list").replaceChildren(...groups.map((g) => groupCard(g, names)), add,
    h("p", { className: "hint", textContent: "「全部节点」指你配置里的所有节点。成员也可以填节点名。" }));
  if (focus) [...$("group-list").querySelectorAll("[data-focus]")].find((el) => el.dataset.focus === focus)?.focus();
}

function groupCard(g, names) {
  const key = (k) => ({ focus: `${k}:${g.name}` });
  const row = (label, ...kids) => h("div", { className: "g-row" }, h("span", { textContent: label }), h("div", {}, ...kids));

  const nameBox = h("input", { value: g.name, autocomplete: "off", ariaLabel: "组名", dataset: key("name") });
  nameBox.addEventListener("change", () => {
    const to = nameBox.value.trim();
    const error = policyError(to) || (to.includes("=") ? "组名不能包含等号" : BUILTIN.has(to) ? "不能和内置策略同名" : to !== g.name && names.includes(to) ? "已有同名的策略组" : "");
    if (error) { nameBox.value = g.name; return toast(error); }
    if (to === g.name) return;
    Object.assign(state, renameGroup(state, g.name, to));
    if (openGroups.delete(g.name)) openGroups.add(to);
    $("final").value = state.final;
    renderList();
    commit();
  });

  const type = h("select", { ariaLabel: `${g.name} 的类型`, dataset: key("type") }, ...Object.entries(GROUP_TYPES).map(([value, t]) => h("option", { value, textContent: `${t}（${value}）` })));
  type.value = g.type;
  type.addEventListener("change", () => editGroup(g, { type: type.value }));

  const chips = g.members.map((m, i) => {
    const first = h("button", { type: "button", textContent: m, title: i ? "移到第一个" : "第一个成员", dataset: key(`m-${m}`) });
    first.addEventListener("click", () => editGroup(g, { members: [m, ...g.members.filter((x) => x !== m)] }));
    const del = h("button", { type: "button", textContent: "×", ariaLabel: `从 ${g.name} 移除 ${m}` });
    del.addEventListener("click", () => editGroup(g, { members: g.members.filter((x) => x !== m) }));
    return h("span", { className: "member" }, first, del);
  });
  const candidates = ["DIRECT", "REJECT", ...names].filter((n) => n !== g.name && !g.members.includes(n));
  const listId = `m-${names.indexOf(g.name)}`;
  const box = h("input", { placeholder: "组名或节点名", autocomplete: "off", ariaLabel: `给 ${g.name} 添加成员`, dataset: key("add") });
  box.setAttribute("list", listId);
  const addMember = () => {
    const m = box.value.trim();
    if (!m) return;
    if (policyError(m)) return toast("成员名不能包含逗号");
    if (m === g.name || g.members.includes(m)) return toast(m === g.name ? "不能添加自己" : "已经是成员");
    box.focus(); // 重绘后焦点回到新的输入框
    editGroup(g, { members: [...g.members, m] });
  };
  box.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); addMember(); } });
  const go = h("button", { type: "button", className: "btn small", textContent: "添加" });
  go.addEventListener("click", addMember);

  const all = h("input", { type: "checkbox", checked: g.all, dataset: key("all") });
  all.addEventListener("change", () => editGroup(g, { all: all.checked }));
  const filter = h("input", { value: g.filter, placeholder: "可选，如 HK|香港", autocomplete: "off", ariaLabel: `${g.name} 的节点筛选`, dataset: key("filter") });
  filter.addEventListener("change", () => editGroup(g, { filter: filter.value.trim() }));

  const reset = h("button", { type: "button", className: "btn small", textContent: g.used ? "恢复默认" : "删除" });
  reset.hidden = !state.groups.some((x) => x.name === g.name);
  reset.addEventListener("click", () => {
    state.groups = state.groups.filter((x) => x.name !== g.name)
      .map((x) => (g.used ? x : { ...x, members: x.members.filter((m) => m !== g.name) }));
    commit();
  });

  const summary = [...g.members, ...(g.all ? [g.filter ? `节点（${g.filter}）` : "全部节点"] : [])].join("、") || "没有成员";
  const card = h("details", { open: openGroups.has(g.name) },
    h("summary", {}, h("b", { textContent: g.name }), h("small", { textContent: `${GROUP_TYPES[g.type]} · ${summary}` })),
    row("组名", nameBox), row("类型", type),
    row("成员", h("div", { className: "members" }, ...chips), h("div", { className: "add-member" }, box, go, h("datalist", { id: listId }, ...candidates.map((value) => h("option", { value }))))),
    row("节点", h("label", { className: "check" }, all, "全部节点"), ...(g.all ? [filter] : [])), reset);
  card.addEventListener("toggle", () => (card.open ? openGroups.add(g.name) : openGroups.delete(g.name)));
  return card;
}

function recommend() {
  const old = structuredClone({ items: state.items, groups: state.groups, withGroups: state.withGroups, tail: state.tail, final: state.final });
  const apply = (s) => {
    Object.assign(state, s);
    $("tail").checked = state.tail;
    $("final").value = state.final;
    setItems(state.items);
  };
  openGroups.clear();
  apply({
    items: sortItems(data.recommended.map(([id, policy]) => ({ id, policy })), data.map, data.order),
    tail: true, final: "PROXY", withGroups: true,
    groups: [{ name: "PROXY", type: "select", members: ["Auto"], all: true, filter: "" }, { name: "Auto", type: "url-test", members: [], all: true, filter: "" }],
  });
  const undo = h("button", { type: "button", className: "btn small", textContent: "撤销" });
  undo.addEventListener("click", () => apply(old));
  $("notice").replaceChildren(h("div", { className: "note" }, h("div", { className: "head" },
    h("span", { textContent: `已载入推荐配置${old.items.length ? `，替换了原来的 ${old.items.length} 个规则` : ""}。` }), undo)));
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

  const groups = state.withGroups ? resolveGroups(state) : null;
  const broken = groups ? groupErrors(groups) : [];
  if (broken.length) return $("result").replaceChildren(h("div", { className: "note warn" }, h("ul", {}, ...broken.map((e) => h("li", { textContent: `策略组${e}。` })))));

  const base = state.base === "site" ? { site: location.origin } : { url: data.bases[state.base] };
  const blocks = generate(state.items, data.map, { ...state, base, groups });
  const all = h("button", { type: "button", className: "btn primary wide", textContent: "复制全部配置" });
  all.addEventListener("click", () => copy(`${blocks.map((b) => b.text).join("\n\n")}\n`, "已复制配置"));
  const out = [all];
  const need = groups ? nodeNames(groups) : resolveGroups({ ...state, groups: [] }).filter((g) => g.used).map((g) => g.name);
  if (need.length) out.push(h("p", { className: "hint", textContent: `配置里需要有这些${groups ? "节点" : "策略组或节点"}：${need.join("、")}` }));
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
  $("with-groups").addEventListener("change", () => { state.withGroups = $("with-groups").checked; commit(); });
  $("recommend").addEventListener("click", recommend);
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
