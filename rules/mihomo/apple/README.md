<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Apple

Apple 全家合集：Apple 账号、官网与在线商店、iCloud、系统更新与 App 下载、推送通知、App Store、Apple Music、Apple TV、Apple Podcasts、Apple News、Apple Intelligence、TestFlight、地图、Siri、天气、证书验证、开发者服务、Shazam、Beats，以及 Apple 官方公布的自有 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.apple.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 包含 | [Apple Intelligence](../apple-intelligence/)、[Apple News](../apple-news/)、[Apple TV](../apple-tv/)、[TestFlight](../testflight/)、[Apple Music](../apple-music/)、[Apple Podcasts](../apple-podcasts/)、[App Store](../app-store/)、[iCloud](../icloud/)、[Apple 系统更新与下载](../apple-update/)、[Apple 推送通知](../apple-push/) |
| 建议策略 | `DIRECT` |
| ASN | AS714 |
| 源文件 | [`data/services/apple.txt`](../../../data/services/apple.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 9 |
| DOMAIN-SUFFIX | 46 |
| DOMAIN-KEYWORD | 1 |
| IP-CIDR | 5 |
| IP-CIDR6 | 5 |
| **合计** | **66** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [apple.yaml](./apple.yaml) | classical | 66 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple/apple.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple/apple.yaml) |
| [apple_domain.txt](./apple_domain.txt) | domain | 55 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple/apple_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple/apple_domain.txt) |
| [apple_ipcidr.txt](./apple_ipcidr.txt) | ipcidr | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple/apple_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple/apple_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  apple:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple/apple.yaml
    path: ./rules/apple.yaml
    interval: 86400

rules:
  - RULE-SET,apple,DIRECT
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉关键词规则）：

```yaml
rule-providers:
  apple-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple/apple_domain.txt
    path: ./rules/apple_domain.txt
    interval: 86400
  apple-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple/apple_ipcidr.txt
    path: ./rules/apple_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,apple-domain,DIRECT
  - RULE-SET,apple-ipcidr,DIRECT,no-resolve
```

- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **推荐用法：合集直连，需要代理的子规则写在前面。** Apple 的大部分服务看的是 Apple 账号的地区（国区 / 美区 / 日区账号切换着用不需要换节点），而且 Apple 在国内有大量 CDN 节点，直连最快；国区 iCloud 由云上贵州运营，必须直连。只有大陆用不了或直连不稳定的服务才需要代理。
- **推荐顺序**（先匹配先生效）：① 需要代理、按地区选节点：[Apple Intelligence](../apple-intelligence/)、[Apple News](../apple-news/)、[Apple TV](../apple-tv/)（指向和账号同地区的节点，News 只开放美英加澳），[TestFlight](../testflight/)（任意代理节点）；② 看情况：[Apple Music](../apple-music/)、[Apple Podcasts](../apple-podcasts/)、[App Store](../app-store/)，用外区账号且直连加载慢时指向代理，否则不用写；③ 最后写本合集，设为 `DIRECT`。[iCloud](../icloud/)、[Apple 系统更新与下载](../apple-update/)、[Apple 推送通知](../apple-push/) 已包含在本合集里随它直连，只有你把本合集整个指向代理时，才需要把它们单独写在前面设为直连。
- 本规则包含上面所有子规则的全部内容，使用本规则时不需要再单独添加它们（除非要让它们走不同的策略）。
- IP 规则 = Apple 在[企业网络文档](https://support.apple.com/en-us/101555)「防火墙」一节公布的自有网段（IPv4 `17.0.0.0/8`，IPv6 `2403:300::/32`、`2620:149::/32`、`2a01:b740::/32`），加上 Apple 自己的 AS714 宣告的其他网段（如 `57.102.0.0/15`、`144.178.0.0/18`，每周自动刷新）。Apple 不对外出租服务器，这些 IP 只有 Apple 自己使用。推送通知、iCloud 等服务的部分连接直接用 IP，靠它匹配。不收 Apple 借用的 Akamai、Cloudflare 等共用 CDN 的 IP，也不收上游列表里 AS714 已不再宣告的旧网段（`63.92.224.0/19` 等）。
- 收录了中国大陆专用的 Apple 域名（`apple.com.cn`、`apple.cn`、`icloud.com.cn`、`api.smoot.apple.cn` 等）。不收只做跳转的品牌保护域名（`ipod.com`、`applestore.de` 等，v2fly 里有几百个）和第三方共用的证书服务（DigiCert 的 `ocsp.digicert.com` 等，其他网站也在用）。

## 数据来源

- 官方：Apple [在企业网络中使用 Apple 产品](https://support.apple.com/en-us/101555)（原 HT210060，列出各服务需要放行的主机名与 Apple 的 IP 段）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/apple)（含其 include 的 apple-dev、apple-pki、apple-update、icloud、itunes 等；去掉品牌保护域名。每周审计只取其中的功能性域名，见 `upstreams.json`）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Apple)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Apple.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/apple_services.conf)（含 [apple_cn.conf](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/apple_cn.conf) 的中国大陆专用主机，交叉核对）
- 国内 CDN：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/apple.china.conf)（在国内有节点、应直连的 Apple 主机）
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS714，登记为 Apple Inc.）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Apple%20Inc..json)
- 官方网页版：[www.apple.com](https://www.apple.com/)（每周审计读取网页及其脚本里引用的域名）
