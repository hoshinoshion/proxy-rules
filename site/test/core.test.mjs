// node --test site/test/*.test.mjs （先运行 python3 scripts/build_site.py）
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { MAIN, PRESETS, REGIONS, SPECIAL, addToAll, defaultPolicy, directFirst, findIssues, findRedundant, findShared, firstMatch, generate, groupErrors, insertItem, insertMember, matchList, nodeNames, parseHost, policyError, refreshFilters, removeGroup, renameGroup, resolveGroups, setFirst, searchList, sortItems } from "../src/core.js";

const data = JSON.parse(readFileSync(new URL("../dist/data.json", import.meta.url)));
const map = new Map(data.rules.map((r) => [r.id, r]));
const item = (id, policy = defaultPolicy(map.get(id))) => ({ id, policy });
const ids = (items) => items.map((x) => x.id);
const issues = (items) => findIssues(items, map, data.order).map((x) => `${x.before}<${x.after}`);
const site = { tool: "mihomo", base: { site: "https://example.com" }, format: "classical", tail: false, final: "PROXY" };

test("README 里写明的顺序都能检查出来", () => {
  for (const [a, b] of [["instagram", "meta"], ["google-ai", "google"], ["youtube", "google"], ["github-copilot", "github"],
    ["xai", "x"], ["steam-download", "steam"], ["playstation-download", "playstation"], ["microsoft-cn", "bing"],
    ["windows-update", "xbox"], ["windows-update", "microsoft-365"], ["apple-tv", "apple"], ["hulu", "disney-plus"],
    ["speedtest-cn", "speedtest"], ["streaming-intl", "streaming-cn"], ["intl", "cn"], ["lan", "netflix"], ["netflix", "cn"]]) {
    assert.deepEqual(issues([item(b, "B"), item(a, "A")]), [`${a}<${b}`]);
    assert.deepEqual(issues([item(a, "A"), item(b, "B")]), []);
    assert.deepEqual(issues([item(b, "S"), item(a, "S")]), [], "策略相同时不提示");
  }
});

test("自动排序：全部规则倒序后仍能排好，且结果稳定", () => {
  const all = data.rules.map((r) => item(r.id, r.id)).reverse();
  const sorted = sortItems(all, map, data.order);
  assert.equal(new Set(ids(sorted)).size, data.rules.length);
  assert.deepEqual(issues(sorted), []);
  assert.deepEqual(sortItems(sorted, map, data.order), sorted);
  assert.equal(sorted[0].id, "lan");
  assert.equal(sorted[1].id, "ads");
  assert.deepEqual(ids(sorted.slice(-2)), ["intl", "cn"]);
});

test("逐个加入规则时放到合适的位置", () => {
  let items = [];
  for (const id of ["cn", "meta", "steam", "ads", "netflix", "intl", "instagram", "steam-download", "lan"]) items = insertItem(items, item(id), map, data.order);
  assert.deepEqual(ids(items), ["lan", "ads", "instagram", "meta", "steam-download", "steam", "netflix", "intl", "cn"]);
});

const insertAll = (...list) => list.reduce((items, id) => insertItem(items, item(id), map, data.order), []);

test("合集之间只因为包含同一个规则而重叠：默认顺序，写反不算错", () => {
  const shared = (items) => findShared(items, data.order).map((x) => `${x.ids}:${x.first}`);
  for (const [a, child] of [["google", "youtube"], ["apple", "apple-tv"]]) {
    const good = [item(a, "A"), item("streaming-intl", "S")];
    const swapped = [...good].reverse();
    assert.deepEqual(issues(good), []);
    assert.deepEqual(issues(swapped), []);
    assert.deepEqual(shared(good), [`${child}:${a}`]);
    assert.deepEqual(shared(swapped), [`${child}:streaming-intl`]);
    assert.deepEqual(shared([item(child, "C"), ...good]), [], "单独选了就不用说明");
    assert.deepEqual(shared([item(a, "A"), item("streaming-intl", "A ")]), [], "策略相同时不说明");
    assert.deepEqual(sortItems(swapped, map, data.order), swapped, "自动排序保留用户的选择");
    assert.deepEqual(ids(sortItems(swapped, map, data.order, true)), [a, "streaming-intl"]);
    assert.deepEqual(insertAll(a, "streaming-intl").map((x) => x.id), [a, "streaming-intl"]);
    assert.deepEqual(insertAll("streaming-intl", a).map((x) => x.id), [a, "streaming-intl"]);
  }
  // 修正其他问题时不会顺带调换
  const items = [item("google", "G"), item("streaming-intl", "S"), item("anthropic", "A")];
  assert.deepEqual(ids(sortItems(items, map, data.order)), ["anthropic", "google", "streaming-intl"]);
});

test("重叠的部分已被前面的规则匹配时不提示", () => {
  assert.deepEqual(issues([item("apple-music", "M"), item("streaming-intl", "S")]), ["streaming-intl<apple-music"]);
  assert.deepEqual(issues([item("apple-tv", "T"), item("apple-music", "M"), item("streaming-intl", "S")]), []);
  assert.deepEqual(issues([item("streaming-intl", "S"), item("google", "G"), item("youtube", "Y")]), ["youtube<streaming-intl"]);
});

test("提示说明后果，策略名首尾的空格不影响比较", () => {
  const [x] = findIssues([item("streaming-intl", "S"), item("netflix", "N")], map, data.order);
  assert.equal(x.text, "现在会走「海外流媒体」的策略，单独设置不生效");
  assert.deepEqual(issues([item("streaming-intl", "S"), item("netflix", "S ")]), []);
  assert.deepEqual(ids(findRedundant([item("netflix", "S "), item("streaming-intl", "S")], map, data.order)), ["netflix"]);
});

test("逐个加入规则时不会产生顺序错误", () => {
  assert.deepEqual(ids(insertAll("google", "netflix", "streaming-intl")), ["google", "netflix", "streaming-intl"]);
  assert.deepEqual(ids(insertAll("apple-music", "spotify", "netflix", "streaming-intl")), ["netflix", "streaming-intl", "apple-music", "spotify"]);
  assert.deepEqual(ids(insertAll("apple", "streaming-intl", "apple-music")), ["streaming-intl", "apple-music", "apple"]);
  assert.deepEqual(ids(insertAll("apple-tv", "apple", "streaming-intl", "apple-music")), ["apple-tv", "apple-music", "apple", "streaming-intl"]);
  // 所有互相有先后要求的规则，按任意顺序加入两个、再加第三个（每个规则策略都不同）
  const linked = [...new Set(data.order.filter((c) => c.hosts || c.prefer).flatMap((c) => [c.before, c.after]))];
  for (const a of linked) for (const b of linked) for (const c of linked) {
    if (new Set([a, b, c]).size < 3) continue;
    const items = [a, b, c].reduce((list, id) => insertItem(list, item(id, id), map, data.order), []);
    if (issues(items).length) assert.fail(`${a}、${b}、${c}：${issues(items)}`);
  }
});

test("无关规则保持用户排的顺序", () => {
  const items = ["spotify", "netflix", "meta", "discord", "whatsapp"].map((x) => item(x));
  assert.deepEqual(ids(sortItems(items, map, data.order)), ["spotify", "netflix", "discord", "whatsapp", "meta"]);
});

test("可省略的规则：策略相同才提示，中间夹着其他规则时不提示", () => {
  const redundant = (items) => ids(findRedundant(items, map, data.order));
  assert.deepEqual(redundant([item("instagram", "M"), item("meta", "M")]), ["instagram"]);
  assert.deepEqual(redundant([item("instagram", "I"), item("meta", "M")]), []);
  assert.deepEqual(redundant([item("windows-update", "DIRECT"), item("microsoft", "DIRECT")]), ["windows-update"]);
  assert.deepEqual(redundant([item("windows-update", "DIRECT"), item("xbox", "PROXY"), item("microsoft", "DIRECT")]), []);
});

test("mihomo 配置", () => {
  const [p, r] = generate([item("115"), item("cn")], map, site);
  assert.match(p.text, /^rule-providers:\n {2}"115":\n {4}type: http\n {4}behavior: classical\n {4}format: yaml\n {4}url: https:\/\/example\.com\/mihomo\/115\.yaml\n/);
  assert.match(p.text, /behavior: domain\n {4}format: mrs\n {4}url: https:\/\/example\.com\/mihomo\/cn\.mrs/);
  assert.equal(r.text, `rules:\n  - RULE-SET,115,115\n  - RULE-SET,cn,DIRECT`);
  const [sp, sr] = generate([item("netflix", "A: B")], map, { ...site, format: "split", base: { url: data.bases.raw }, tail: true });
  assert.match(sp.text, /url: https:\/\/raw\.githubusercontent\.com\/hoshinoshion\/proxy-rules\/main\/rules\/mihomo\/netflix\/netflix_domain\.txt/);
  assert.deepEqual(sr.text.split("\n"), ["rules:", "  - 'RULE-SET,netflix-domain,A: B'", "  - 'RULE-SET,netflix-ipcidr,A: B,no-resolve'", "  - GEOIP,CN,DIRECT", "  - MATCH,PROXY"]);
});

test("Surge 配置", () => {
  const [b] = generate([item("netflix"), item("cn")], map, { ...site, tool: "surge", tail: true });
  assert.equal(b.text, "RULE-SET,https://example.com/surge/netflix.list,Netflix\nDOMAIN-SET,https://example.com/surge/cn.txt,DIRECT\nGEOIP,CN,DIRECT\nFINAL,PROXY");
  assert.equal(b.title, "[Rule]");
});

test("默认配置里只有英文", () => {
  const all = data.rules.map((r) => item(r.id));
  for (const tool of ["mihomo", "surge"]) {
    for (const b of generate(all, map, { ...site, tool, tail: true })) assert.match(b.text, /^[\x20-\x7e\n]+$/);
  }
});

const names = (groups) => groups.map((g) => g.name);

test("推荐配置：顺序正确、没有多余的规则，策略组齐全", () => {
  const items = sortItems(data.recommended.map(([id, policy]) => ({ id, policy })), map, data.order, true);
  assert.ok(ids(items).indexOf("google") < ids(items).indexOf("streaming-intl"));
  assert.deepEqual(findShared(items, data.order), []);
  assert.deepEqual(issues(items), []);
  assert.deepEqual(findRedundant(items, map, data.order), []);
  const groups = resolveGroups({ items, tail: true, final: "PROXY", groups: [] });
  assert.equal(groups[0].name, "PROXY");
  assert.deepEqual(new Set(names(groups)), new Set(items.map((x) => x.policy).filter((p) => !["DIRECT", "REJECT"].includes(p))));
  assert.deepEqual(groupErrors(groups), []);
});

test("策略组：默认组、引用到的组、节点名", () => {
  const items = [item("netflix"), item("lan")];
  const auto = { name: "Auto", type: "url-test", members: [], all: true, filter: "HK" };
  const state = { items, tail: false, final: "PROXY", groups: [] };
  assert.deepEqual(names(resolveGroups(state)), ["PROXY", "Netflix"]);
  const custom = resolveGroups({ ...state, groups: [{ name: "Netflix", type: "select", members: ["Auto", "JP 01"], all: false, filter: "" }, auto] });
  assert.deepEqual(names(custom), ["Auto", "Netflix"]);
  assert.deepEqual(nodeNames(custom), ["JP 01"]);
  assert.equal(custom.find((g) => g.name === "Auto").used, false);
});

test("策略组：改名同步到规则、其余流量和其他组", () => {
  const s = renameGroup({ items: [item("netflix"), item("google", "PROXY")], final: "PROXY", groups: [{ name: "Netflix", type: "select", members: ["PROXY"], all: false, filter: "" }] }, "PROXY", "Main");
  assert.equal(s.items[1].policy, "Main");
  assert.equal(s.final, "Main");
  assert.deepEqual(s.groups[0].members, ["Main"]);
  assert.deepEqual(names(resolveGroups({ ...s, tail: true })), ["Main", "Netflix"]);
});

const members = (state) => Object.fromEntries(resolveGroups(state).map((g) => [g.name, g.members.join()]));

test("策略组：默认设置对所有没单独修改的组生效", () => {
  const own = { name: "YouTube", type: "select", members: ["DIRECT"], all: false, filter: "" };
  const state = { items: [item("netflix"), item("telegram"), item("youtube")], tail: true, final: "Main", groups: [own], defaults: { type: "select", members: [MAIN, "JP 01"], all: false, filter: "" } };
  assert.deepEqual(members(state), { Main: "", Netflix: "Main,JP 01", Telegram: "Main,JP 01", YouTube: "DIRECT" });
  // 只改默认选项的组仍然跟随默认设置
  const netflix = resolveGroups(state).find((g) => g.name === "Netflix");
  const groups = setFirst(state.groups, netflix, "JP 01");
  assert.deepEqual(members({ ...state, groups }).Netflix, "JP 01,Main");
  assert.deepEqual(members({ ...state, groups, defaults: { ...state.defaults, members: [MAIN, "HK 01", "JP 01"] } }).Netflix, "JP 01,Main,HK 01");
  // 规则移除后，只记录了默认选项的组不再输出
  assert.equal(members({ ...state, groups, items: [item("telegram")] }).Netflix, undefined);
});

test("策略组：地区组加进所有组，移除后不留引用", () => {
  let state = { items: [item("netflix"), item("telegram")], tail: false, final: "PROXY", groups: [], defaults: null };
  const before = members(state);
  for (const r of REGIONS.slice(0, 2)) state = { ...state, ...addToAll(state, { name: r.name, type: "url-test", members: [], all: true, filter: r.filter }) };
  assert.deepEqual(members(state), { PROXY: "HK,JP", Netflix: "DIRECT,PROXY,HK,JP", Telegram: "DIRECT,PROXY,HK,JP", HK: "", JP: "" });
  assert.deepEqual(groupErrors(resolveGroups(state)), []);
  assert.deepEqual(nodeNames(resolveGroups(state)), []);
  state = { ...state, groups: setFirst(state.groups, resolveGroups(state).find((g) => g.name === "Netflix"), "HK") };
  for (const r of REGIONS.slice(0, 2)) state = { ...state, ...removeGroup(state, r.name) };
  assert.deepEqual(members(state), before);
});

test("地区筛选：匹配常见节点名，不误伤", () => {
  const test = (code, name) => new RegExp(REGIONS.find((r) => r.name === code).filter).test(name);
  for (const [code, name] of [["HK", "HK01"], ["HK", "🇭🇰 香港 IEPL"], ["US", "US-LA 1"], ["US", "美国 02"], ["JP", "Tokyo JP_3"], ["SG", "Singapore"]]) assert.ok(test(code, name), name);
  for (const [code, name] of [["US", "RUSSIA 1"], ["US", "AUS 02"], ["SG", "MSG"]]) assert.ok(!test(code, name), name);
});

test("其他地区：不含前面几个地区的节点和流量、到期等提示条目", () => {
  const others = new RegExp(REGIONS.at(-1).filter);
  assert.deepEqual(REGIONS.map((r) => r.name), ["HK", "JP", "US", "SG", "TW", "KR", "Others"]);
  for (const name of ["英国 01", "🇩🇪 法兰克福", "RUSSIA 1", "AUS 02", "马来西亚 家宽"]) assert.ok(others.test(name), name);
  for (const name of ["HK01", "🇯🇵 东京", "IEPL 美国 02", "狮城 1", "台灣", "Seoul 3", "剩余流量：15G", "套餐到期：2027-01-01", "距离下次重置 5 天", "流量：3GB", "Traffic: 3GB"]) assert.ok(!others.test(name), name);
});

test("特殊节点：匹配家宽、星链、住宅、蜂窝等，不误伤", () => {
  const special = new RegExp(SPECIAL.filter);
  for (const name of ["美国家宽 01", "日本 星链", "US Starlink", "英国住宅", "香港 5G", "HK 4G 2", "台湾 商宽", "JP-ISP", "Residential 1"]) assert.ok(special.test(name), name);
  for (const name of ["香港 01", "剩余流量：15G", "日本 5Gbps", "套餐 1.5G", "CRISP"]) assert.ok(!special.test(name), name);
});

test("节点组：按勾选的先后排列，分流组里 DIRECT 在最前", () => {
  let state = { items: [item("netflix")], tail: false, final: "PROXY", groups: [], defaults: null };
  for (const code of ["US", "Special", "HK"]) state = { ...state, ...addToAll(state, { name: code, type: "select", members: [], all: true, filter: PRESETS.find((p) => p.name === code).filter }) };
  assert.deepEqual(members(state), { PROXY: "US,Special,HK", Netflix: "DIRECT,PROXY,US,Special,HK", US: "", Special: "", HK: "" });
  assert.deepEqual(names(resolveGroups(state)), ["PROXY", "US", "Special", "HK", "Netflix"]);
  assert.deepEqual(insertMember(["PROXY", "DIRECT", "REJECT"], "JP"), ["PROXY", "JP", "DIRECT", "REJECT"]);
});

test("早期版本保存的默认设置把 DIRECT 移到最前，调整过的不动", () => {
  const d = (...members) => ({ type: "select", members, all: false, filter: "" });
  assert.deepEqual(directFirst(d(MAIN, "HK", "DIRECT")).members, ["DIRECT", MAIN, "HK"]);
  assert.deepEqual(directFirst(d("HK", MAIN, "DIRECT")).members, ["HK", MAIN, "DIRECT"]);
  assert.equal(directFirst(null), null);
});

test("早期版本保存的地区筛选换成现在的，自己改过的不动", () => {
  const g = (filter) => ({ name: "JP", type: "select", members: [], all: true, filter });
  const [old, own] = refreshFilters([g("(?<![A-Za-z])JP(?![A-Za-z])|日本|Japan"), g("日本")]);
  assert.equal(old.filter, REGIONS[1].filter);
  assert.equal(own.filter, "日本");
});

test("策略组：空组和循环引用报错", () => {
  const g = (name, ...members) => ({ name, type: "select", members, all: false, filter: "" });
  assert.equal(groupErrors([g("A")]).length, 1);
  assert.equal(groupErrors([g("A", "B"), g("B", "A")]).length, 2);
  assert.deepEqual(groupErrors([g("A", "B", "C"), g("B", "C"), g("C", "DIRECT")]), []);
});

test("策略组的输出", () => {
  const groups = [{ name: "PROXY", type: "select", members: ["Auto"], all: true, filter: "" }, { name: "Auto", type: "url-test", members: [], all: true, filter: "HK|香港" }, { name: "123", type: "select", members: ["no", "DIRECT"], all: false, filter: "" }];
  const [m] = generate([item("lan")], map, { ...site, groups });
  assert.equal(m.text, `proxy-groups:
  - name: PROXY
    type: select
    proxies:
      - Auto
    include-all: true
  - name: Auto
    type: url-test
    include-all: true
    filter: 'HK|香港'
    url: https://www.gstatic.com/generate_204
    interval: 300
  - name: '123'
    type: select
    proxies:
      - 'no'
      - DIRECT`);
  const [s] = generate([item("lan")], map, { ...site, tool: "surge", groups });
  assert.equal(s.text, "PROXY = select, Auto, include-all-proxies=true\nAuto = url-test, include-all-proxies=true, policy-regex-filter=HK|香港\n123 = select, no, DIRECT");
});

test("域名查询", () => {
  assert.equal(parseHost(" https://www.Netflix.com:443/browse?a=1 "), "www.netflix.com");
  assert.equal(parseHost("例子.中国"), "xn--fsqu00a.xn--fiqs8s");
  assert.equal(parseHost("8.8.8.8"), "");
  assert.equal(parseHost("a b"), "");
  const list = { domain: new Set(["a.example.com"]), suffix: new Set(["example.org", "cn"]), keyword: ["speedtest"] };
  assert.deepEqual(matchList("a.example.com", list), { type: "DOMAIN", value: "a.example.com" });
  assert.equal(matchList("b.example.com", list), null);
  assert.deepEqual(matchList("x.example.org", list), { type: "DOMAIN-SUFFIX", value: "example.org" });
  assert.equal(matchList("notexample.org", list), null);
  assert.deepEqual(matchList("my-speedtest.net", list), { type: "DOMAIN-KEYWORD", value: "speedtest" });
  const matches = new Map([["speedtest", { type: "DOMAIN-KEYWORD" }], ["intl", { type: "DOMAIN-SUFFIX" }]]);
  const items = [item("lan"), item("speedtest"), item("intl")];
  assert.equal(firstMatch(items, matches, map, { tool: "mihomo", format: "classical" }).id, "speedtest");
  assert.equal(firstMatch(items, matches, map, { tool: "mihomo", format: "split" }).id, "intl");
  assert.equal(firstMatch(items, matches, map, { tool: "surge", format: "split" }).id, "speedtest");
});

test("策略名检查", () => {
  assert.equal(policyError("香港节点"), "");
  assert.ok(policyError(" "));
  assert.ok(policyError("a,b"));
});

test("域名查询：输入一部分也能找到", () => {
  const list = { domain: new Set(["api.mynetflix.test"]), suffix: new Set(["netflix.com", "netflix.net", "nflxvideo.net", "cdn.netflix.com.example"]), keyword: ["netflix"] };
  const { count, top } = searchList("netflix", list, 3);
  assert.equal(count, 5);
  assert.deepEqual(top, ["netflix", "netflix.com", "netflix.net"]);
  assert.deepEqual(searchList("video", list), { count: 1, top: ["nflxvideo.net"] });
  assert.equal(searchList("spotify", list).count, 0);
});
