<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Meta

Meta 全家桶合集：Facebook、Messenger、Instagram、WhatsApp、Threads、Meta AI（含 Muse）、Quest（Oculus）与 Meta 自有 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://about.meta.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 包含 | [Facebook](../facebook/)、[Instagram](../instagram/)、[WhatsApp](../whatsapp/)、[Threads](../threads/)、[Meta AI](../meta-ai/)、[Quest](../quest/)、[Messenger](../messenger/)、[Muse](../muse/) |
| ASN | AS32934、AS63293、AS54115 |
| 源文件 | [`data/services/meta.txt`](../../../data/services/meta.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 67 |
| IP-CIDR | 81 |
| IP-CIDR6 | 45 |
| PROCESS-NAME | 17 |
| **合计** | **211** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [meta.list](./meta.list) | RULE-SET | 211 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/meta/meta.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/meta/meta.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/meta/meta.list,Meta
```

- 示例里的 `Meta` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 本规则包含 Facebook（含 Messenger）、Instagram、WhatsApp、Threads、Meta AI、Muse、Quest 规则的全部内容，使用本规则时不需要再单独添加它们。
- 想让不同产品走不同节点时，把对应的细分规则写在 Meta 之前即可，先匹配先生效。
- IP 规则来自 Meta 的三个 ASN（AS32934 主网络、AS63293 边缘节点、AS54115 企业网络），各产品共用这些 IP，因此只在合集中提供。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/meta)（人工筛选）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Facebook%2C%20Inc..json)
- 官方：Meta 开发者支持建议按 [AS32934 的路由](https://communityforums.atmeta.com/discussions/dev-unity/firewall-rule-sets/818396) 放行 Meta 服务器；IP 段交叉核对 [MetaCubeX geoip](https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geoip/facebook.list)
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)
