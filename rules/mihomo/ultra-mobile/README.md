<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Ultra Mobile

美国虚拟运营商 Ultra Mobile（T-Mobile 网络）：官网、网上营业厅与 App、SIM / eSIM 激活（含 eSIM 下载服务器）、帮助中心，以及 Wi-Fi Calling 用到的 T-Mobile 网关

| 项目 | 内容 |
| --- | --- |
| 分类 | 通信 |
| 官网 | https://www.ultramobile.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/ultra-mobile.txt`](../../../data/services/ultra-mobile.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 2 |
| IP-CIDR | 2 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [ultra-mobile.yaml](./ultra-mobile.yaml) | classical | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ultra-mobile/ultra-mobile.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ultra-mobile/ultra-mobile.yaml) |
| [ultra-mobile_domain.txt](./ultra-mobile_domain.txt) | domain | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ultra-mobile/ultra-mobile_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ultra-mobile/ultra-mobile_domain.txt) |
| [ultra-mobile_ipcidr.txt](./ultra-mobile_ipcidr.txt) | ipcidr | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ultra-mobile/ultra-mobile_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ultra-mobile/ultra-mobile_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  ultra-mobile:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ultra-mobile/ultra-mobile.yaml
    path: ./rules/ultra-mobile.yaml
    interval: 86400

rules:
  - RULE-SET,ultra-mobile,Ultra Mobile
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  ultra-mobile-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ultra-mobile/ultra-mobile_domain.txt
    path: ./rules/ultra-mobile_domain.txt
    interval: 86400
  ultra-mobile-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ultra-mobile/ultra-mobile_ipcidr.txt
    path: ./rules/ultra-mobile_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,ultra-mobile-domain,Ultra Mobile
  - RULE-SET,ultra-mobile-ipcidr,Ultra Mobile,no-resolve
```

- 示例里的 `Ultra Mobile` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 激活和账户管理在 `my.ultramobile.com`，建议指向美国节点。
- Ultra Mobile 与 Mint Mobile 同属 T-Mobile，但网站和 App 是分开的，本规则不收 Mint Mobile。
- Ultra Mobile 使用 T-Mobile 网络，Wi-Fi Calling 连的是 T-Mobile 的 ePDG 网关，本规则收了这些主机和它们所在的 IP 段，以及 E911 地址设置服务器。
- Wi-Fi Calling 走 UDP 500 / 4500（IPsec），节点需要支持 UDP；第一次开启和填写 E911 地址时需要美国 IP。使用 fake-ip 时，需要把 ePDG 域名加入 fake-ip 过滤，让手机拿到真实 IP，否则无法连接：mihomo 在 `dns.fake-ip-filter` 中加入 `+.pub.3gppnetwork.org`，Surge 在 `always-real-ip` 中加入 `*.pub.3gppnetwork.org`。IPsec 流量不带域名，过滤后靠本规则收录的 T-Mobile ePDG IP 段匹配，本规则需放在 GEOIP、MATCH 之前。E911 地址设置走 HTTPS，不需要过滤。
- T-Mobile 的 Wi-Fi Calling 主机、IP 段和 eSIM 下载服务器与 [Red Pocket](../red-pocket/) 规则相同，两条规则可以单独使用。

## 数据来源

- 官方：[Ultra Mobile：Wi-Fi Talk & Text](https://www.ultramobile.com/wifi-talk-text/)、[eSIM](https://www.ultramobile.com/esim/)（FAQ 里的 eSIM 手动激活链接含 SM-DP+ 地址）
- Wi-Fi Calling 主机：[河马：美国运营商 Wi-Fi Calling 所需端口和域名](https://www.iamhippo.com/2022-10/1776.html)、[MCNC：Allowing WiFi Calling](https://cne.mcnc.org/posts/allowing-wifi-calling/)；ePDG 主机名按 3GPP TS 23.003 由 MCC / MNC 组成（T-Mobile 310-260）
- fake-ip 过滤：[OpenClash #3884](https://github.com/vernesong/OpenClash/issues/3884)（fake-ip 下 Wi-Fi Calling 无法连接，加入 `+.pub.3gppnetwork.org` 过滤后解决）
- [Netify](https://www.netify.ai/resources/hostnames/epdg.epc.mnc260.mcc310.pub.3gppnetwork.org)（T-Mobile ePDG 解析出的 IP，人工核对；ePDG 按解析位置返回不同 IP，2026-12 核对均在下面两个网段内）；T-Mobile IP 段：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS21928 宣告的 208.54.0.0/17、208.54.128.0/19；不用 208.54.0.0/16，其中 208.54.192.0/19 登记在 CenturyLink 名下）
