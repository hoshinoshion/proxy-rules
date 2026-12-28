// 配置生成页
import { copy, load, loadData, save, toast } from "/app.js";
import { BUILTIN, DEFAULTS, GROUP_TYPES, MAIN, PRESETS, SPECIAL, addToAll, defaultPolicy, directFirst, findIssues, findRedundant, findShared, generate, groupErrors, insertItem, insertMember, isPreset, mainGroup, nodeNames, policyError, refreshFilters, removeGroup, renameGroup, resolveGroups, setFirst, sortItems } from "/core.js";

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
/** 策略对应的颜色：DIRECT、REJECT 固定，其他策略按出现的先后分配。 */
function policyColor(policy) {
  const p = policy.trim();
  if (p === "DIRECT") return "direct";
  if (p.startsWith("REJECT")) return "reject";
  const names = [...new Set(state.items.map((x) => x.policy.trim()).filter((x) => !BUILTIN.has(x)))];
  return names.includes(p) ? String(names.indexOf(p) % 8) : "none";
}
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
    $("picker").append(h("details", {}, h("summary", {}, h("span", { textContent: cat }), picked), ...rules.map((r) => {
      const box = h("input", { type: "checkbox", value: r.id });
      box.addEventListener("change", () => setItems(box.checked
        ? insertItem(state.items, { id: r.id, policy: defaultPolicy(r) }, data.map, data.order)
        : state.items.filter((x) => x.id !== r.id)));
      return h("label", { title: r.summary, dataset: { search: `${r.id} ${r.name} ${r.target} ${r.summary} ${cat}`.toLowerCase() } },
        box, h("span", { textContent: r.name }), ...(r.collection ? [h("span", { className: "tag", textContent: "合集" })] : []));
    })));
  }
  const none = h("p", { className: "empty", textContent: "没有找到", hidden: true });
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
    g.querySelector("b").textContent = n || "";
  }
}

function move(from, to) {
  const items = [...state.items];
  items.splice(to, 0, ...items.splice(from, 1));
  setItems(items);
}

/** 给每一行标上所走策略的颜色。改一个策略可能影响其他策略的颜色，所以整列重涂。 */
function paint() {
  [...$("list").children].forEach((li, i) => { li.dataset.color = policyColor(state.items[i].policy); });
}

function renderList() {
  $("list").replaceChildren(...state.items.map((item, i) => {
    const n = name(item.id);
    const policy = h("input", { value: item.policy, autocomplete: "off", ariaLabel: `${n} 的策略`, className: "policy" });
    policy.setAttribute("list", "policies");
    policy.addEventListener("input", () => { item.policy = policy.value; paint(); commit(); });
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
      h("span", { className: "row-tools" }, h("span", { className: "nudge" }, btn("上移", "↑", i - 1), btn("下移", "↓", i + 1)), del));
  }));
  paint();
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
const DEFAULT_ID = "\0"; // 编辑窗口里代表「默认设置」
let editing = null; // 正在编辑的组名，或 DEFAULT_ID
let filtering = false; // 刚选了「按名称筛选」、还没填筛选词
// 在输入框里改完直接点按钮时，先触发 change 再触发 click。这时重绘会换掉正要点的按钮，点击就丢了，所以等松开后再重绘
let pressed = false;
let hold = false;
let stale = false; // 有推迟的重绘
const editText = (change) => { hold = pressed; try { change(); } finally { hold = false; } };

/** 单独修改一个组，之后不再跟随默认设置。 */
function editGroup(g, change) {
  const { used, follow, ...rest } = { ...g, ...change };
  const i = state.groups.findIndex((x) => x.name === g.name);
  if (i < 0) state.groups.push(rest);
  else state.groups[i] = rest;
  commit();
}

const button = (text, props, onClick) => {
  const el = h("button", { type: "button", className: "btn small", textContent: text, ...props });
  el.addEventListener("click", onClick);
  return el;
};
const PENCIL = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l1-4L16.5 4.5a2.1 2.1 0 0 1 3 3L8 19z"/></svg>';
const editButton = (id, label) => button("", { className: "icon", innerHTML: PENCIL, ariaLabel: `编辑${label}`, title: "编辑", dataset: { focus: `edit:${id}` } }, () => openEditor(id));
const seg = (label, options, value, onChange) => {
  const el = h("div", { className: "seg", ariaLabel: label }, ...options.map(([v, text]) => {
    const b = h("button", { type: "button", textContent: text, dataset: { focus: `seg:${label}:${v}` } });
    b.setAttribute("aria-pressed", v === value);
    b.addEventListener("click", () => onChange(v));
    return b;
  }));
  el.setAttribute("role", "group");
  return el;
};

/** 节点组：预设的，以及自己新加、规则没有直接用到的。其余是分流组。 */
const isNode = (g, main) => isPreset(g) || (g.name !== main && !g.used);
const isRegion = (g) => isPreset(g) && g.name !== SPECIAL.name;

/** 重绘后把焦点放回原来的控件。 */
function redraw(box, ...kids) {
  const focus = box.contains(document.activeElement) && document.activeElement.dataset.focus;
  box.replaceChildren(...kids);
  if (focus) [...box.querySelectorAll("[data-focus]")].find((el) => el.dataset.focus === focus)?.focus();
}

function renderGroups() {
  $("with-groups").checked = state.withGroups;
  const empty = !state.items.length;
  $("groups-blank").hidden = !empty;
  $("groups-off").hidden = empty || state.withGroups;
  $("groups").hidden = empty || !state.withGroups;
  if ($("groups").hidden) { if ($("editor").open) $("editor").close(); return; }

  const groups = resolveGroups(state);
  const names = groups.map((g) => g.name);
  const main = mainGroup(state.final);
  const section = (title, tools, ...kids) => h("section", { className: "g-section" }, h("div", { className: "head" }, h("h3", { textContent: title }), tools), ...kids);

  // 节点组：预设的可以勾选，自己新加的直接列出
  const regionType = state.regionType || groups.find(isRegion)?.type || "select";
  const setRegionType = (type) => {
    state.regionType = type;
    state.groups = state.groups.map((g) => (isRegion(g) ? { ...g, type } : g));
    commit();
  };
  const tile = (g, label, code, box) => h("div", { className: "tile" },
    h("label", {}, ...(box ? [box] : []), h("span", { textContent: label }), h("small", { textContent: [code, ...(g && g.type !== "select" ? [GROUP_TYPES[g.type]] : [])].filter(Boolean).join(" · ") })),
    ...(g ? [editButton(g.name, label)] : []));
  const presets = PRESETS.map((p) => {
    const g = groups.find((x) => x.name === p.name && isPreset(x));
    const box = h("input", { type: "checkbox", checked: !!g, dataset: { focus: `preset:${p.name}` } });
    box.addEventListener("change", () => {
      if (!g && names.includes(p.name)) { box.checked = false; return toast(`已有名为 ${p.name} 的策略组`); }
      Object.assign(state, g ? removeGroup(state, p.name)
        : addToAll(state, { name: p.name, type: p === SPECIAL ? "select" : regionType, members: [], all: true, filter: p.filter }));
      commit();
    });
    return tile(g, p.label, p.name, box);
  });
  const add = button("新增", {}, () => {
    let n = 1;
    while (names.includes(`Group ${n}`)) n++;
    Object.assign(state, addToAll(state, { name: `Group ${n}`, type: "select", members: [], all: true, filter: "" }));
    commit();
    openEditor(`Group ${n}`);
    $("editor").querySelector('[data-focus="name"]').select();
  });

  // 分流组：规则用到的组
  const row = (g) => {
    const more = g.name === main ? "主策略组" : g.follow ? "" : g.type === "select" ? "单独设置" : `单独设置，${GROUP_TYPES[g.type]}`;
    const el = h("div", { className: "g-item", dataset: { color: policyColor(g.name) } }, h("b", { textContent: g.name }), h("small", { textContent: more }));
    if (g.type === "select" && g.members.length > 1) el.append(firstPicker(g, `first:${g.name}`, (m) => { state.groups = setFirst(state.groups, g, m); commit(); }));
    el.append(editButton(g.name, g.name));
    return el;
  };
  redraw($("groups"),
    section("节点组", h("div", { className: "g-tools" }, h("span", { textContent: "地区组" }),
      seg("地区组", [["select", "手动选择"], ["url-test", "自动测速"]], regionType, setRegionType), add),
    h("div", { className: "tiles" }, ...presets, ...groups.filter((g) => isNode(g, main) && !isPreset(g)).map((g) => tile(g, g.name, "")))),
    section("分流组", button("默认设置", { dataset: { focus: `edit:${DEFAULT_ID}` } }, () => openEditor(DEFAULT_ID)),
      h("div", {}, ...groups.filter((g) => !isNode(g, main)).map(row))));
  if (editing !== null) hold ? stale = true : renderEditor(groups);
}

function firstPicker(g, focus, onChange) {
  const pick = h("select", { ariaLabel: `${g.name}默认走`, title: "默认走", dataset: { focus } }, ...g.members.map((m) => h("option", { value: m, textContent: m })));
  pick.addEventListener("change", () => onChange(pick.value));
  return pick;
}

// ---- 编辑窗口：默认设置和各个组共用，改动立即生效 ----
function openEditor(id) {
  editing = id;
  filtering = false;
  renderEditor(resolveGroups(state));
  $("editor").showModal();
  $("editor").focus(); // 不自动进入输入框，免得手机弹出键盘
}

function closeEditor() {
  const id = editing;
  editing = null;
  [...$("groups").querySelectorAll("[data-focus]")].find((el) => el.dataset.focus === `edit:${id}`)?.focus();
}

/** 按最新的状态取编辑窗口的内容，窗口里的控件都通过它修改；组已不存在时返回空。 */
function currentForm(groups = resolveGroups(state)) {
  if (editing === DEFAULT_ID) return defaultsForm(groups);
  const g = groups.find((x) => x.name === editing);
  return g && groupForm(g, groups.map((x) => x.name));
}

/** 默认设置当作一个组来编辑。 */
function defaultsForm(groups) {
  const main = mainGroup(state.final);
  const following = groups.filter((g) => g.follow);
  const changed = groups.filter((g) => g.used && !g.follow && !isPreset(g) && g.name !== main);
  const base = state.defaults || DEFAULTS;
  const g = { ...base, name: "默认设置", members: base.members.map((m) => (m === MAIN ? main : m)) };
  const edit = (change) => {
    const next = { ...g, ...change };
    state.defaults = { type: next.type, members: next.members.map((m) => (m === main ? MAIN : m)), all: next.all, filter: next.filter };
    commit();
  };
  // 恢复时保留已勾选的节点组，否则页面显示已勾选，各组里却没有
  const initial = { ...DEFAULTS, members: groups.filter(isPreset).reduce((list, x) => insertMember(list, x.name), DEFAULTS.members) };
  return {
    g, edit,
    first: (m) => edit({ members: [m, ...g.members.filter((x) => x !== m)] }),
    hint: `${following.length} 个分流组共用这份设置`,
    refuse: (m) => (following.some((x) => x.name === m) ? "这个组跟随默认设置，不能作为它的选项" : ""),
    actions: [
      ...(changed.length ? [button(`重置 ${changed.length} 个单独设置的组`, {}, () => {
        state.groups = state.groups.filter((x) => !changed.some((c) => c.name === x.name));
        commit();
      })] : []),
      ...(JSON.stringify(base) === JSON.stringify(initial) ? [] : [button("恢复初始设置", {}, () => { state.defaults = initial; commit(); })]),
    ],
  };
}

function groupForm(g, names) {
  const stored = state.groups.some((x) => x.name === g.name && !x.follow);
  return {
    g, edit: (change) => editGroup(g, change),
    first: (m) => { state.groups = setFirst(state.groups, g, m); commit(); },
    hint: g.follow ? "跟随默认设置，修改选项后改为单独设置" : "",
    refuse: (m) => (m === g.name ? "不能添加自己" : ""),
    rename: (to) => {
      const error = policyError(to) || (to.includes("=") || to.startsWith("@") ? "名称不能包含等号或以 @ 开头" : BUILTIN.has(to) ? "不能和内置策略同名" : names.includes(to) ? "已有同名的策略组" : "");
      if (error) return error;
      editing = to;
      Object.assign(state, renameGroup(state, g.name, to));
      $("final").value = state.final;
      renderList();
      commit();
      return "";
    },
    actions: !stored ? [] : g.used
      ? [button("恢复默认设置", {}, () => { state.groups = state.groups.filter((x) => x.name !== editing); commit(); })]
      : [button("删除", {}, () => { const name = editing; $("editor").close(); Object.assign(state, removeGroup(state, name)); commit(); })],
  };
}

function renderEditor(groups) {
  stale = false;
  const form = currentForm(groups);
  if (!form) return $("editor").close();
  const { g, hint, refuse, rename, actions } = form;
  const target = editing !== DEFAULT_ID;
  const names = groups.map((x) => x.name);
  const edit = (change) => currentForm().edit(change);
  const main = mainGroup(state.final);
  const error = h("p", { className: "err" });
  error.setAttribute("role", "alert");
  const field = (label, ...kids) => h("div", { className: "field" }, h("span", { textContent: label }), h("div", {}, ...kids));

  const fields = [];
  if (rename) {
    const box = h("input", { value: g.name, autocomplete: "off", ariaLabel: "名称", dataset: { focus: "name" } });
    box.addEventListener("change", () => {
      const to = box.value.trim();
      let problem = "";
      if (to !== g.name) editText(() => { problem = rename(to); });
      if (problem || to === g.name) { box.value = g.name; error.textContent = problem; }
    });
    fields.push(field("名称", box));
  }
  const type = h("select", { ariaLabel: "类型", dataset: { focus: "type" } }, ...Object.entries(GROUP_TYPES).map(([value, t]) => h("option", { value, textContent: `${t}（${value}）` })));
  type.value = g.type;
  type.addEventListener("change", () => edit({ type: type.value }));
  fields.push(field("类型", type));

  // 分流组常用的选项直接点选，其他分流组和节点名用输入框添加；节点组主要靠筛选节点，只列出已有的成员
  const node = target && isNode(g, main);
  const common = node ? [] : [main, ...groups.filter((x) => isNode(x, main)).map((x) => x.name), "DIRECT", "REJECT"];
  const shown = [...new Set([...common, ...g.members])].filter((m) => m !== g.name);
  const chips = shown.map((m) => {
    const on = g.members.includes(m);
    const chip = h("button", { type: "button", textContent: m, dataset: { focus: `m:${m}` } });
    chip.setAttribute("aria-pressed", on);
    chip.addEventListener("click", () => { const { members } = currentForm().g; edit({ members: on ? members.filter((x) => x !== m) : insertMember(members, m) }); });
    return chip;
  });
  const box = h("input", { placeholder: node ? "策略组或节点名" : "其他策略组或节点名", autocomplete: "off", ariaLabel: "添加选项", dataset: { focus: "add" } });
  box.setAttribute("list", "editor-names");
  const addMember = () => {
    const m = box.value.trim();
    if (!m) return;
    const problem = policyError(m) || refuse(m) || (g.members.includes(m) ? "已经选了" : "");
    if (problem) { error.textContent = problem; return; }
    box.focus(); // 重绘后焦点回到新的输入框
    edit({ members: insertMember(currentForm().g.members, m) });
  };
  box.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); addMember(); } });
  const others = names.filter((n) => !shown.includes(n) && !refuse(n)).map((value) => h("option", { value }));
  const options = [field(node ? "其他成员" : "选项", h("div", { className: "toggles" }, ...chips),
    h("div", { className: "add-member" }, box, button("添加", {}, addMember), h("datalist", { id: "editor-names" }, ...others)))];
  if (g.type === "select" && g.members.length > 1) options.push(field("默认走", firstPicker(g, "first", (m) => currentForm().first(m))));

  const mode = !g.all ? "none" : g.filter || filtering ? "filter" : "all";
  const nodes = h("select", { ariaLabel: "节点", dataset: { focus: "nodes" } }, ...[["none", "不加入"], ["all", "全部节点"], ["filter", "按名称筛选"]].map(([value, text]) => h("option", { value, textContent: text })));
  nodes.value = mode;
  nodes.addEventListener("change", () => { filtering = nodes.value === "filter"; edit({ all: nodes.value !== "none", filter: filtering ? currentForm().g.filter : "" }); });
  const kids = [nodes];
  if (mode === "filter") {
    const filter = h("textarea", { value: g.filter, rows: g.filter.length > 40 ? 4 : 1, placeholder: "如 香港|HK", spellcheck: false, ariaLabel: "筛选", dataset: { focus: "filter" } });
    filter.addEventListener("change", () => editText(() => edit({ filter: filter.value.replace(/\s*\n\s*/g, "").trim() })));
    kids.push(filter, h("p", { className: "hint", textContent: "用 | 分隔多个关键字，支持正则" }));
  }
  fields.push(...(node ? [field("节点", ...kids), ...options] : [...options, field("节点", ...kids)]));

  const done = button("完成", { className: "btn small primary", dataset: { focus: "done" } }, () => $("editor").close());
  redraw($("editor"), h("div", { className: "form" }, h("h2", { id: "editor-title", textContent: (target && isPreset(g) && PRESETS.find((p) => p.name === g.name).label) || g.name }),
    ...(hint ? [h("p", { className: "hint", textContent: hint })] : []), ...fields, error,
    h("div", { className: "actions" }, ...actions, done)));
}

function recommend() {
  const old = structuredClone({ items: state.items, groups: state.groups, withGroups: state.withGroups, defaults: state.defaults, tail: state.tail, final: state.final });
  const apply = (s) => {
    Object.assign(state, s);
    $("tail").checked = state.tail;
    $("final").value = state.final;
    setItems(state.items);
  };
  apply({
    items: sortItems(data.recommended.map(([id, policy]) => ({ id, policy })), data.map, data.order, true),
    tail: true, final: "PROXY", withGroups: true, defaults: null,
    groups: [{ name: "PROXY", type: "select", members: ["Auto"], all: true, filter: "" }, { name: "Auto", type: "url-test", members: [], all: true, filter: "" }],
  });
  const undo = h("button", { type: "button", className: "btn small", textContent: "撤销" });
  undo.addEventListener("click", () => apply(old));
  $("notice").replaceChildren(h("div", { className: "note" }, h("div", { className: "head" },
    h("span", { textContent: `已载入推荐配置${old.items.length ? `，替换了原有的 ${old.items.length} 个规则` : ""}` }), undo)));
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
      h("ul", {}, ...issues.map((x) => h("li", { textContent: `「${name(x.before)}」应在「${name(x.after)}」之前：${x.text}` })))));
  }
  const shared = findShared(state.items, data.order);
  if (shared.length) {
    out.push(h("div", { className: "note" }, ...shared.map((x) => {
      const names = x.ids.map(name).join("、");
      return h("div", { textContent: `${names} 会跟着写在前面的「${name(x.first)}」走；想跟着「${name(x.second)}」走，调换两者即可` });
    })));
  }
  if (redundant.length) {
    const drop = h("button", { type: "button", className: "btn small", textContent: "全部移除" });
    drop.addEventListener("click", () => setItems(state.items.filter((x) => !redundant.some((r) => r.id === x.id))));
    out.push(h("div", { className: "note" }, h("div", { className: "head" }, h("strong", { textContent: `${redundant.length} 个规则可以省略` }), drop),
      h("ul", {}, ...redundant.map((x) => h("li", { textContent: `${name(x.id)}：已包含在「${name(x.parent)}」里` })))));
  }
  $("issues").replaceChildren(...out);
}

function renderResult() {
  for (const b of document.querySelectorAll("[data-tool]")) b.setAttribute("aria-pressed", b.dataset.tool === state.tool);
  $("fmt-wrap").hidden = state.tool !== "mihomo";
  $("final").disabled = !state.tail;
  if (!state.items.length) return $("result").replaceChildren(h("p", { className: "empty", textContent: "还没有选择规则" }));
  const errors = state.items.map((x) => [name(x.id), policyError(x.policy)]);
  if (state.tail) errors.push(["其余", policyError(state.final)]);
  const bad = errors.filter(([, e]) => e);
  if (bad.length) return $("result").replaceChildren(h("div", { className: "note warn" }, h("ul", {}, ...bad.map(([n, e]) => h("li", { textContent: `${n}：${e}。` })))));

  const groups = state.withGroups ? resolveGroups(state) : null;
  const broken = groups ? groupErrors(groups) : [];
  if (broken.length) return $("result").replaceChildren(h("div", { className: "note warn" }, h("ul", {}, ...broken.map((e) => h("li", { textContent: `策略组${e}。` })))));

  const base = state.base === "site" ? { site: location.origin } : { url: data.bases[state.base] };
  const blocks = generate(state.items, data.map, { ...state, base, groups });
  const out = [];
  if (blocks.length === 1 || !blocks[0].section) { // Surge 有两段时只能分段复制：不带段名连在一起没法用
    const all = h("button", { type: "button", className: "btn primary wide", textContent: "复制配置" });
    all.addEventListener("click", () => copy(`${blocks.map((b) => b.text).join("\n\n")}\n`, "已复制配置"));
    out.push(all);
  }
  const need = groups ? nodeNames(groups) : resolveGroups({ ...state, groups: [], defaults: null }).filter((g) => g.used).map((g) => g.name);
  if (need.length) out.push(h("p", { className: "hint", textContent: `需要这些${groups ? "节点" : "策略组或节点"}：${need.join("、")}` }));
  const lost = state.tool === "mihomo" && state.format === "split" ? state.items.filter((x) => data.map.get(x.id).lost.length) : [];
  if (lost.length) out.push(h("p", { className: "hint", textContent: `以下规则缺少关键词或进程部分：${lost.map((x) => name(x.id)).join("、")}` }));
  for (const b of blocks) {
    const btn = h("button", { type: "button", className: "btn small", textContent: "复制" });
    btn.addEventListener("click", () => copy(b.text, `已复制 ${b.title}`));
    out.push(h("div", { className: "code" }, btn, ...(b.section ? [h("code", { className: "section", textContent: b.title })] : []), h("pre", { tabIndex: 0, ariaLabel: b.title }, h("code", { textContent: b.text }))));
  }
  $("result").replaceChildren(...out);
}

try {
  data = await loadData();
  const known = state.items.filter((x) => data.map.has(x.id));
  if (known.length < state.items.length) toast("已移除失效的规则");
  // 早期版本默认用中文规则名作策略组名，换成现在的英文名
  state.items = known.map((x) => (x.policy === data.map.get(x.id).name ? { ...x, policy: defaultPolicy(data.map.get(x.id)) } : x));
  state.groups = refreshFilters(state.groups);
  if (!state.directFirst) Object.assign(state, { defaults: directFirst(state.defaults), directFirst: true }); // 只换一次，之后以用户的调整为准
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
  $("groups-on").addEventListener("click", () => { state.withGroups = true; commit(); });
  $("editor").addEventListener("close", closeEditor);
  let outside = false; // 在窗口外按下并松开才关闭，拖选文字时不会误关
  $("editor").addEventListener("pointerdown", (e) => { pressed = true; outside = e.target === $("editor"); }, true);
  $("editor").addEventListener("keydown", () => { pressed = false; }, true);
  $("editor").addEventListener("click", (e) => { if (outside && e.target === $("editor")) $("editor").close(); });
  addEventListener("pointerup", () => {
    if (!pressed) return;
    pressed = false;
    setTimeout(() => { if (stale && editing !== null) renderEditor(resolveGroups(state)); }); // 等 click 处理完
  });
  const views = document.querySelectorAll("[data-view]");
  const showView = (view) => {
    for (const b of views) b.setAttribute("aria-pressed", b.dataset.view === view);
    $("view-rules").hidden = document.querySelector(".tools").hidden = view !== "rules";
    $("view-groups").hidden = view !== "groups";
  };
  for (const b of views) b.addEventListener("click", () => showView(b.dataset.view));
  showView("rules");
  // 窄屏一次只显示一步
  const steps = document.querySelectorAll("button[data-step]");
  const showStep = (step) => {
    $("gen").dataset.step = step;
    for (const b of steps) b.setAttribute("aria-pressed", b.dataset.step === step);
  };
  for (const b of steps) b.addEventListener("click", () => { showStep(b.dataset.step); scrollTo(0, 0); });
  showStep(state.items.length ? "order" : "pick");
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
  $("gen").replaceWith(h("p", { className: "empty", textContent: "加载失败，请刷新重试" }));
}
