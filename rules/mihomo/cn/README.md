<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 国内域名

服务器或权威 DNS 在中国大陆的网站域名，约 11 万条，用作直连兜底

| 项目 | 内容 |
| --- | --- |
| 分类 | 地区 |
| 探索时间 | 2026-12-15 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/cn.txt`](../../../data/services/cn.txt) |
| 域名列表 | [`data/region/cn.txt`](../../../data/region/cn.txt)（每周从上游同步生成） |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 8 |
| DOMAIN-SUFFIX | 110096 |
| **合计** | **110104** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [cn.mrs](./cn.mrs) | domain（mrs） | 110104 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cn/cn.mrs) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/cn/cn.mrs) |
| [cn_domain.txt](./cn_domain.txt) | domain | 110104 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cn/cn_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/cn/cn_domain.txt) |

## 使用

推荐用 mrs 二进制格式，体积小、加载快：

```yaml
rule-providers:
  cn:
    type: http
    behavior: domain
    format: mrs
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cn/cn.mrs
    path: ./rules/cn.mrs
    interval: 86400

rules:
  - RULE-SET,cn,DIRECT
```

也可以用文本格式（内容相同）：把 `format` 改成 `text`，链接和路径换成 `cn_domain.txt`。本规则不提供 classical 格式：classical 会逐条比对，十几万条会明显拖慢每个连接。


## 注意事项

- 写在所有服务规则之后、`GEOIP,CN` 和最终规则之前，并写在[海外域名](../intl/)之后。推荐顺序：各服务规则 → `intl` → `cn` → `GEOIP,CN` → `MATCH`。
- 不收整个 `.cn` 等顶级域名：部分外国网站的 `.cn` 域名在国内被墙（如 `bloomberg.cn`、`google.cn`），需要走代理。没有收录的 `.cn` 网站交给后面的 `GEOIP,CN` 按服务器位置判断。只收公司专用的品牌顶级域名（`.baidu`、`.taobao` 等）。
- GFWList 收录的域名不会出现在本规则里；本规则的后缀下有被墙的子域名时，它们在[海外域名](../intl/)里，所以要把 `intl` 写在前面。
- 只提供纯域名格式（mihomo 的 domain / mrs、Surge 的 DOMAIN-SET）。条目由每周审计从上游同步，不逐条验证；要排除某个域名，在 `data/audit/ignore.txt` 写 `cn,<域名>`。

## 数据来源

- [felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list)（`accelerated-domains.china.conf`，权威 DNS 在中国大陆的域名）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/geolocation-cn)（`geolocation-cn`，去掉标了 `@!cn` 的条目）
- [gfwlist/gfwlist](https://github.com/gfwlist/gfwlist)：其中收录的域名从本规则去掉
- 交叉核对 [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/ChinaMax)（`ChinaMax`）
