<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Wikipedia

维基百科及维基媒体基金会的全部项目：Wikipedia、Wikimedia Commons、Wikidata、维基词典、维基文库、维基导游、MediaWiki、Toolforge 等，以及维基媒体自有 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.wikipedia.org |
| 探索时间 | 2026-12-14 |
| ASN | AS14907 |
| 源文件 | [`data/services/wikipedia.txt`](../../../data/services/wikipedia.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 20 |
| IP-CIDR | 6 |
| IP-CIDR6 | 10 |
| **合计** | **36** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [wikipedia.list](./wikipedia.list) | RULE-SET | 36 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/wikipedia/wikipedia.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/wikipedia/wikipedia.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/wikipedia/wikipedia.list,Wikipedia
```

- 示例里的 `Wikipedia` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 只浏览不受节点影响；**编辑**时注意，维基媒体的[禁止开放代理政策](https://meta.wikimedia.org/wiki/No_open_proxies)会封禁公共代理、VPN 和机房 IP 的编辑权限，常用的代理节点很可能已被封，需要固定一个没被封的节点，或申请 IP 封禁豁免。
- IP 规则 = 维基媒体基金会的 ASN（AS14907），维基媒体所有项目都在自有网络上，ASN 前缀每周自动刷新。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/wikimedia)（`wikimedia`）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Wikimedia)（`Wikimedia`）
- 官方：[Wikitech：IP and AS allocations](https://wikitech.wikimedia.org/wiki/IP_and_AS_allocations)（维基媒体的 IPv6 地址分配，交叉核对 ASN 前缀）
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)
