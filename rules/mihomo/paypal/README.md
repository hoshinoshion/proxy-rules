<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# PayPal

PayPal：网页版与 App、登录与付款、商户结账按钮与接口（含 Braintree）、PayPal.Me 收款链接、帮助与社区，以及 PayPal 自有 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.paypal.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| ASN | AS17012、AS1449 |
| 源文件 | [`data/services/paypal.txt`](../../../data/services/paypal.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 12 |
| IP-CIDR | 20 |
| IP-CIDR6 | 1 |
| **合计** | **33** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [paypal.yaml](./paypal.yaml) | classical | 33 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paypal/paypal.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/paypal/paypal.yaml) |
| [paypal_domain.txt](./paypal_domain.txt) | domain | 12 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paypal/paypal_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/paypal/paypal_domain.txt) |
| [paypal_ipcidr.txt](./paypal_ipcidr.txt) | ipcidr | 21 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paypal/paypal_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/paypal/paypal_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  paypal:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paypal/paypal.yaml
    path: ./rules/paypal.yaml
    interval: 86400

rules:
  - RULE-SET,paypal,PayPal
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  paypal-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paypal/paypal_domain.txt
    path: ./rules/paypal_domain.txt
    interval: 86400
  paypal-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paypal/paypal_ipcidr.txt
    path: ./rules/paypal_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,paypal-domain,PayPal
  - RULE-SET,paypal-ipcidr,PayPal,no-resolve
```

- 示例里的 `PayPal` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- PayPal 会根据登录 IP 做风险判断，**建议固定指向账号所在国家 / 地区的同一个节点**，频繁换 IP 容易触发验证或风控。
- 中国大陆账号（PayPal 中国站 `paypal.cn`）也收在本规则里；中国大陆账号登录和付款用的仍是 `www.paypal.com`。
- IP 规则 = PayPal 的两个 ASN（AS17012、AS1449）。AS17012 的网段与 PayPal 官方公布的服务器 IP 段一致；ASN 前缀每周自动刷新。
- 只收 PayPal 本身和商户结账用到的 Braintree；不收 Venmo、Xoom、Honey 等 PayPal 旗下的其他品牌，也不收 `paypal-login.com`、`paypa1.com` 这类防仿冒注册的品牌保护域名和拼写变体（只跳转到主站）。

## 数据来源

- 官方：[PayPal 帮助中心：PayPal 服务器的 IP 地址](https://www.paypal.com/us/cshelp/article/what-are-the-ip-addresses-for-paypal-nvpsoap-servers-ts1056)（接口主机名与 IP 段）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/PayPal%2C%20Inc..json)（只取 PayPal 与 Braintree）；[Netify：PayPal](https://www.netify.ai/resources/applications/paypal)（公司域名与 ASN，人工核对）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/paypal)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PayPal)（人工筛选，大部分是品牌保护域名）
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/domestic.ts)（PayPal 部分，交叉核对）
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)
- 官方网页版：[www.paypal.com/](https://www.paypal.com/)（每周审计读取网页及其脚本里引用的域名）
