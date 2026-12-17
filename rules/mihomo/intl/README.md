<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 海外域名

中国大陆以外的网站域名，以及在国内被墙的域名，约 2.6 万条，用作代理兜底

| 项目 | 内容 |
| --- | --- |
| 分类 | 地区 |
| 探索时间 | 2026-12-15 |
| 建议策略 | `PROXY` |
| 源文件 | [`data/services/intl.txt`](../../../data/services/intl.txt) |
| 域名列表 | [`data/region/intl.txt`](../../../data/region/intl.txt)（每周从上游同步生成） |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 100 |
| DOMAIN-SUFFIX | 26385 |
| **合计** | **26485** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [intl.mrs](./intl.mrs) | domain（mrs） | 26485 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/intl/intl.mrs) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/intl/intl.mrs) |
| [intl_domain.txt](./intl_domain.txt) | domain | 26485 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/intl/intl_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/intl/intl_domain.txt) |

## 使用

推荐用 mrs 二进制格式，体积小、加载快：

```yaml
rule-providers:
  intl:
    type: http
    behavior: domain
    format: mrs
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/intl/intl.mrs
    path: ./rules/intl.mrs
    interval: 86400

rules:
  - RULE-SET,intl,PROXY
```

也可以用文本格式（内容相同）：把 `format` 改成 `text`，链接和路径换成 `intl_domain.txt`。本规则不提供 classical 格式：classical 会逐条比对，十几万条会明显拖慢每个连接。


## 注意事项

- 写在所有服务规则之后、`GEOIP,CN` 和最终规则之前，并写在[国内域名](../cn/)之前。推荐顺序：各服务规则 → `intl` → `cn` → `GEOIP,CN` → `MATCH`。写在 `GEOIP,CN` 之前，命中的域名不需要在本地解析，可以避开 DNS 污染。
- 示例里的 `PROXY` 请换成你实际的代理策略组。部分条目与本项目建议直连的规则（Apple、Microsoft、Steam 游戏下载等）重叠，把那些规则写在本规则之前即可。
- v2fly 中标了 `@cn`（在国内有服务器或节点）的条目不收。
- 只提供纯域名格式（mihomo 的 domain / mrs、Surge 的 DOMAIN-SET）。条目由每周审计从上游同步，不逐条验证；要排除某个域名，在 `data/audit/ignore.txt` 写 `intl,<域名>`。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/geolocation-!cn)（`geolocation-!cn`，去掉标了 `@cn` 的条目）
- [gfwlist/gfwlist](https://github.com/gfwlist/gfwlist)（在国内被墙的域名）
- 交叉核对 [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Global)（`Global`）
