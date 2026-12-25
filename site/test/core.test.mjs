// node --test site/test/*.test.mjs （先运行 python3 scripts/build_site.py）
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import test from "node:test";
import { defaultPolicy, findIssues, findRedundant, generate, insertItem, policyError, sortItems } from "../src/core.js";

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
  assert.equal(b.text, "[Rule]\nRULE-SET,https://example.com/surge/netflix.list,Netflix\nDOMAIN-SET,https://example.com/surge/cn.txt,DIRECT\nGEOIP,CN,DIRECT\nFINAL,PROXY");
});

test("默认配置里只有英文", () => {
  const all = data.rules.map((r) => item(r.id));
  for (const tool of ["mihomo", "surge"]) {
    for (const b of generate(all, map, { ...site, tool, tail: true })) assert.match(b.text, /^[\x20-\x7e\n]+$/);
  }
});

test("策略名检查", () => {
  assert.equal(policyError("香港节点"), "");
  assert.ok(policyError(" "));
  assert.ok(policyError("a,b"));
});
