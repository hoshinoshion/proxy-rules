<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Telegram

Telegram 客户端、网页版、Telegraph、Fragment 等官方服务，以及 Telegram 官方公布的 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://telegram.org |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| ASN | AS62041、AS62014、AS59930、AS44907、AS211157 |
| 源文件 | [`data/services/telegram.txt`](../../../data/services/telegram.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 19 |
| IP-CIDR | 8 |
| IP-CIDR6 | 4 |
| PROCESS-NAME | 9 |
| **合计** | **40** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [telegram.yaml](./telegram.yaml) | classical | 40 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/telegram/telegram.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/telegram/telegram.yaml) |
| [telegram_domain.txt](./telegram_domain.txt) | domain | 19 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/telegram/telegram_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/telegram/telegram_domain.txt) |
| [telegram_ipcidr.txt](./telegram_ipcidr.txt) | ipcidr | 12 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/telegram/telegram_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/telegram/telegram_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  telegram:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/telegram/telegram.yaml
    path: ./rules/telegram.yaml
    interval: 86400

rules:
  - RULE-SET,telegram,Telegram
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  telegram-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/telegram/telegram_domain.txt
    path: ./rules/telegram_domain.txt
    interval: 86400
  telegram-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/telegram/telegram_ipcidr.txt
    path: ./rules/telegram_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,telegram-domain,Telegram
  - RULE-SET,telegram-ipcidr,Telegram,no-resolve
```

- 示例里的 `Telegram` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **一定要用带 IP 的规则**（mihomo 的 classical 规则集，或 domain + ipcidr 两个都用）：Telegram 客户端大多直接连数据中心 IP，不经过域名，只用域名规则会导致消息收发失败。
- IP 规则 = Telegram 官方 [cidr.txt](https://core.telegram.org/resources/cidr.txt) 里的全部网段 + Telegram 的 5 个 ASN（AS62041、AS62014、AS59930、AS44907、AS211157）。ASN 前缀每周自动刷新；官方列表每周审计对比，出现新网段会在审计 PR 里提示。
- 不含 TON 区块链（`ton.org`、`toncenter.com`）和第三方钱包：它们由独立的 TON 基金会和第三方运营，不是 Telegram 公司的服务。第三方客户端（Nekogram、Nagram 等）的进程名已收录，但它们自己的更新 / 统计接口不收。

## 数据来源

- 官方：[Telegram 公布的 IP 段 cidr.txt](https://core.telegram.org/resources/cidr.txt)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/telegram)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Telegram)
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Telegram.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Telegram%20Messenger%20LLP.json)
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)
- 官方网页版：[web.telegram.org/k/](https://web.telegram.org/k/)（每周审计读取网页及其脚本里引用的域名）
