<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Netflix

Netflix 网页、客户端、API 与 Open Connect 视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.netflix.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| ASN | AS2906、AS40027、AS55095 |
| 源文件 | [`data/services/netflix.txt`](../../../data/services/netflix.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 25 |
| DOMAIN-KEYWORD | 4 |
| IP-CIDR | 16 |
| IP-CIDR6 | 7 |
| PROCESS-NAME | 1 |
| **合计** | **55** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [netflix.yaml](./netflix.yaml) | classical | 55 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/netflix/netflix.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/netflix/netflix.yaml) |
| [netflix_domain.txt](./netflix_domain.txt) | domain | 27 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/netflix/netflix_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/netflix/netflix_domain.txt) |
| [netflix_ipcidr.txt](./netflix_ipcidr.txt) | ipcidr | 23 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/netflix/netflix_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/netflix/netflix_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  netflix:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/netflix/netflix.yaml
    path: ./rules/netflix.yaml
    interval: 86400

rules:
  - RULE-SET,netflix,Netflix
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  netflix-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/netflix/netflix_domain.txt
    path: ./rules/netflix_domain.txt
    interval: 86400
  netflix-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/netflix/netflix_ipcidr.txt
    path: ./rules/netflix_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,netflix-domain,Netflix
  - RULE-SET,netflix-ipcidr,Netflix,no-resolve
```

- 示例里的 `Netflix` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- IP 规则来自 Netflix 自有 ASN，覆盖 Open Connect 缓存节点；部署在运营商机房内的 OCA 节点使用运营商 IP，只能靠域名规则匹配。
- Netflix 部分 API 部署在 AWS，主机名形如 `apiproxy-device-prod-nlb-*.amazonaws.com`，只能用关键词规则匹配，因此 mihomo 的 domain 规则集不含这部分。
- 未收录 `cookielaw.org`、`onetrust.com`、`us-west-2.amazonaws.com` 等多个网站共用的第三方域名，避免误伤。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/netflix)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Netflix)
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Netflix.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（交叉核对）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Netflix%2C%20Inc..json)
- 官方：[Netflix 给 ISP 的说明](https://help.netflix.com/en/node/715999389577828)（Open Connect 缓存节点与 AS2906）
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `netflix`）
- 官方网页版：[www.netflix.com/](https://www.netflix.com/)（每周审计读取网页及其脚本里引用的域名）
