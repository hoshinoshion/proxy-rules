// 配置生成页
import { copy, load, loadData, save, toast } from "/app.js";
import { BUILTIN, DEFAULTS, GROUP_TYPES, MAIN, REGIONS, addToAll, defaultPolicy, findIssues, findRedundant, findShared, generate, groupErrors, insertItem, mainGroup, nodeNames, policyError, removeGroup, renameGroup, resolveGroups, setFirst, sortItems } from "/core.js";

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
const openGroups = new Set();
const DEFAULT_CARD = "\0"; // 默认设置那张卡片的展开状态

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

function renderGroups() {
  $("with-groups").checked = state.withGroups;
  $("groups").hidden = !state.withGroups || !state.items.length;
  if ($("groups").hidden) return;
  const focus = document.activeElement?.dataset?.focus;
  const groups = resolveGroups(state);
  const names = groups.map((g) => g.name);
  const main = mainGroup(state.final);

  const following = groups.filter((g) => g.follow);
  const changed = groups.filter((g) => g.used && !g.follow && g.name !== main);
  const base = state.defaults || DEFAULTS;
  const shown = { ...base, name: "默认设置", members: base.members.map((m) => (m === MAIN ? main : m)) };
  const setDefaults = (change) => {
    const next = { ...shown, ...change };
    state.defaults = { type: next.type, members: next.members.map((m) => (m === main ? MAIN : m)), all: next.all, filter: next.filter };
    commit();
  };
  // 恢复时保留已点选的地区组，否则按钮显示已选，各组里却没有
  const picked = REGIONS.map((r) => r.name).filter((n) => state.groups.some((g) => g.name === n && !g.follow));
  const initial = picked.length ? { ...DEFAULTS, members: [MAIN, ...picked, "DIRECT"] } : null;
  const same = JSON.stringify(state.defaults || DEFAULTS) === JSON.stringify(initial || DEFAULTS);
  const defaults = groupCard({
    g: shown, id: DEFAULT_CARD, edit: setDefaults,
    note: `${following.length} 个组共用`,
    candidates: ["DIRECT", "REJECT", ...groups.filter((g) => !g.follow).map((g) => g.name)],
    refuse: (m) => (following.some((g) => g.name === m) ? "这个组本身跟随默认设置，不能作为默认成员" : ""),
    extra: [
      ...(changed.length ? [button(`重置 ${changed.length} 个单独修改的组`, {}, () => {
        state.groups = state.groups.filter((x) => !changed.some((g) => g.name === x.name));
        commit();
      })] : []),
      ...(same ? [] : [button("恢复初始", {}, () => { state.defaults = initial; commit(); })]),
    ],
  });
  defaults.classList.add("g-default");

  const regions = h("div", { className: "regions" }, h("span", { textContent: "地区组" }), ...REGIONS.map((r) => {
    const on = picked.includes(r.name);
    const el = button(r.label, { dataset: { focus: `region:${r.name}` }, title: `${r.name}：在名称含 ${r.label} 的节点里自动测速` }, () => {
      if (!on && names.includes(r.name)) return toast(`已有名为 ${r.name} 的策略组`);
      Object.assign(state, on ? removeGroup(state, r.name)
        : addToAll(state, { name: r.name, type: "url-test", members: [], all: true, filter: r.filter }));
      commit();
    });
    el.setAttribute("aria-pressed", on);
    return el;
  }));

  const add = button("新增策略组", {}, () => {
    let n = 1;
    while (names.includes(`Group ${n}`)) n++;
    openGroups.add(`Group ${n}`);
    Object.assign(state, addToAll(state, { name: `Group ${n}`, type: "url-test", members: [], all: true, filter: "" }));
    commit();
    $("group-list").querySelector(`[data-focus="name:Group ${n}"]`).select();
  });
  $("group-list").replaceChildren(defaults, regions,
    h("p", { className: "hint", textContent: "添加后可在各组里选用；右侧下拉框是默认选项" }),
    ...groups.map((g) => ruleGroupCard(g, names)), add);
  if (focus) [...$("group-list").querySelectorAll("[data-focus]")].find((el) => el.dataset.focus === focus)?.focus();
}

function ruleGroupCard(g, names) {
  const rename = (to) => {
    const error = policyError(to) || (to.includes("=") || to.startsWith("@") ? "组名不能包含等号或以 @ 开头" : BUILTIN.has(to) ? "不能和内置策略同名" : names.includes(to) ? "已有同名的策略组" : "");
    if (error) { toast(error); return false; }
    Object.assign(state, renameGroup(state, g.name, to));
    if (openGroups.delete(g.name)) openGroups.add(to);
    $("final").value = state.final;
    renderList();
    commit();
    return true;
  };
  const stored = state.groups.some((x) => x.name === g.name && !x.follow);
  return groupCard({
    g, id: g.name, rename, edit: (change) => editGroup(g, change),
    first: (m) => { state.groups = setFirst(state.groups, g, m); commit(); },
    note: g.follow ? "" : `${GROUP_TYPES[g.type]} · ${[...g.members, ...(g.all ? [g.filter ? "筛选的节点" : "全部节点"] : [])].join("、") || "没有成员"}`,
    candidates: ["DIRECT", "REJECT", ...names].filter((n) => n !== g.name),
    refuse: (m) => (m === g.name ? "不能添加自己" : ""),
    extra: [
      ...(g.follow ? [h("p", { className: "hint", textContent: "跟随默认设置，修改后独立" })] : []),
      ...(stored ? [g.used ? button("恢复默认", {}, () => { state.groups = state.groups.filter((x) => x.name !== g.name); commit(); })
        : button("删除", {}, () => { Object.assign(state, removeGroup(state, g.name)); commit(); })] : []),
    ],
  });
}

/** 一张可展开的编辑卡片，默认设置和各个组共用。没有 rename / first 时不显示对应的控件。 */
function groupCard({ g, id, note, edit, rename, first, candidates, refuse, extra }) {
  const key = (k) => ({ focus: `${k}:${id}` });
  const row = (label, ...kids) => h("div", { className: "g-row" }, h("span", { textContent: label }), h("div", {}, ...kids));
  const open = openGroups.has(id);

  const toggle = h("button", { type: "button", className: "g-toggle", dataset: key("toggle") }, h("b", { textContent: g.name }), h("small", { textContent: note }));
  toggle.setAttribute("aria-expanded", open);
  toggle.addEventListener("click", () => { if (!openGroups.delete(id)) openGroups.add(id); renderGroups(); });
  const head = h("div", { className: "g-head" }, toggle);
  if (first && g.type === "select" && g.members.length > 1) {
    const pick = h("select", { ariaLabel: `${g.name} 默认走`, title: "默认走哪个", dataset: key("first") }, ...g.members.map((m) => h("option", { value: m, textContent: m })));
    pick.addEventListener("change", () => first(pick.value));
    head.append(pick);
  }
  const card = h("div", { className: "g-card", dataset: { color: policyColor(g.name) } }, head);
  if (!open) return card;

  const body = h("div", { className: "g-body" });
  card.append(body);
  if (rename) {
    const box = h("input", { value: g.name, autocomplete: "off", ariaLabel: "组名", dataset: key("name") });
    box.addEventListener("change", () => { const to = box.value.trim(); if (to === g.name || !rename(to)) box.value = g.name; });
    body.append(row("组名", box));
  }
  const type = h("select", { ariaLabel: `${g.name} 的类型`, dataset: key("type") }, ...Object.entries(GROUP_TYPES).map(([value, t]) => h("option", { value, textContent: `${t}（${value}）` })));
  type.value = g.type;
  type.addEventListener("change", () => edit({ type: type.value }));

  const chips = g.members.map((m, i) => {
    const front = h("button", { type: "button", textContent: m, title: i ? "移到第一个" : "第一个成员", dataset: key(`m-${m}`) });
    front.addEventListener("click", () => (first ? first(m) : edit({ members: [m, ...g.members.filter((x) => x !== m)] })));
    const del = h("button", { type: "button", textContent: "×", ariaLabel: `从${g.name}移除 ${m}` });
    del.addEventListener("click", () => edit({ members: g.members.filter((x) => x !== m) }));
    return h("span", { className: "member" }, front, del);
  });
  const listId = `members-${[...openGroups].indexOf(id)}`;
  const box = h("input", { placeholder: "组名或节点名", autocomplete: "off", ariaLabel: `给${g.name}添加成员`, dataset: key("add") });
  box.setAttribute("list", listId);
  const addMember = () => {
    const m = box.value.trim();
    if (!m) return;
    const error = policyError(m) || refuse(m) || (g.members.includes(m) ? "已经是成员" : "");
    if (error) return toast(error);
    box.focus(); // 重绘后焦点回到新的输入框
    edit({ members: [...g.members, m] });
  };
  box.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.isComposing) { e.preventDefault(); addMember(); } });
  const options = candidates.filter((n) => !g.members.includes(n)).map((value) => h("option", { value }));

  const all = h("input", { type: "checkbox", checked: g.all, dataset: key("all") });
  all.addEventListener("change", () => edit({ all: all.checked }));
  const filter = h("input", { value: g.filter, placeholder: "筛选，如 HK|香港", autocomplete: "off", ariaLabel: `${g.name}的节点筛选`, dataset: key("filter") });
  filter.addEventListener("change", () => edit({ filter: filter.value.trim() }));

  body.append(row("类型", type),
    row("成员", h("div", { className: "members" }, ...chips), h("div", { className: "add-member" }, box, button("添加", {}, addMember), h("datalist", { id: listId }, ...options))),
    row("节点", h("label", { className: "check" }, all, "全部节点"), ...(g.all ? [filter] : [])),
    h("div", { className: "g-extra" }, ...extra));
  return card;
}

function recommend() {
  const old = structuredClone({ items: state.items, groups: state.groups, withGroups: state.withGroups, defaults: state.defaults, tail: state.tail, final: state.final });
  const apply = (s) => {
    Object.assign(state, s);
    $("tail").checked = state.tail;
    $("final").value = state.final;
    setItems(state.items);
  };
  openGroups.clear();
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
  $("final-wrap").hidden = !state.tail;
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
