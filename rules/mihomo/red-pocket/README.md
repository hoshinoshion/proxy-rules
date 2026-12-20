<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Red Pocket

美国虚拟运营商 Red Pocket Mobile：官网、网上营业厅与 App、SIM / eSIM 激活（三张网的 eSIM 下载服务器）、帮助中心，以及 Wi-Fi Calling 和可视语音信箱用到的 AT&T、T-Mobile 主机

| 项目 | 内容 |
| --- | --- |
| 分类 | 通信 |
| 官网 | https://www.redpocket.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/red-pocket.txt`](../../../data/services/red-pocket.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 9 |
| DOMAIN-SUFFIX | 6 |
| IP-CIDR | 3 |
| **合计** | **18** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [red-pocket.yaml](./red-pocket.yaml) | classical | 18 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/red-pocket/red-pocket.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/red-pocket/red-pocket.yaml) |
| [red-pocket_domain.txt](./red-pocket_domain.txt) | domain | 15 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/red-pocket/red-pocket_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/red-pocket/red-pocket_domain.txt) |
| [red-pocket_ipcidr.txt](./red-pocket_ipcidr.txt) | ipcidr | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/red-pocket/red-pocket_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/red-pocket/red-pocket_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  red-pocket:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/red-pocket/red-pocket.yaml
    path: ./rules/red-pocket.yaml
    interval: 86400

rules:
  - RULE-SET,red-pocket,Red Pocket
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  red-pocket-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/red-pocket/red-pocket_domain.txt
    path: ./rules/red-pocket_domain.txt
    interval: 86400
  red-pocket-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/red-pocket/red-pocket_ipcidr.txt
    path: ./rules/red-pocket_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,red-pocket-domain,Red Pocket
  - RULE-SET,red-pocket-ipcidr,Red Pocket,no-resolve
```

- 示例里的 `Red Pocket` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 官方说明 SIM / eSIM 激活只能在美国进行，激活、转号时请指向美国节点。
- Red Pocket 的 Wi-Fi Calling 只支持 GSMA（AT&T 网络）和 GSMT（T-Mobile 网络），本规则收了这两张网的 ePDG 网关、E911 地址设置服务器和 AT&T 可视语音信箱；CDMA（Verizon 网络）不支持 Wi-Fi Calling。
- Wi-Fi Calling 走 UDP 500 / 4500（IPsec），节点需要支持 UDP；第一次开启和填写 E911 地址时需要美国 IP。使用 fake-ip 时，需要把 ePDG 域名加入 fake-ip 过滤，让手机拿到真实 IP，否则无法连接：mihomo 在 `dns.fake-ip-filter` 中加入 `+.pub.3gppnetwork.org`、`+.epdg.epc.att.net`、`+.epdg.epc.att-idns.net`，Surge 在 `always-real-ip` 中加入 `*.pub.3gppnetwork.org`、`epdg.epc.att.net`、`epdg.epc.att-idns.net`。AT&T（GSMA）网络的 ePDG 有两种名字：AT&T 官方列出的 `epdg.epc.att.net`，以及按 3GPP 规则组成的 `epdg.epc.mnc410.mcc310.pub.3gppnetwork.org`（CNAME 到前者，最终解析到 `epdg.epc.att-idns.net`），两种在实际流量中都出现过，只过滤 `+.pub.3gppnetwork.org` 时 AT&T 卡的 Wi-Fi Calling 无法连接。修改过滤后，重连 Wi-Fi 或开关一次飞行模式，让手机丢掉缓存的假 IP。IPsec 流量不带域名，过滤后靠本规则收录的两张网 ePDG IP 段匹配，本规则需放在 GEOIP、MATCH 之前。E911 地址设置和可视语音信箱走 HTTPS，不需要过滤。
- eSIM 下载服务器（SM-DP+）由 IDEMIA、G+D、Verizon 托管，本规则只收 Red Pocket 官方设置页写明的具体主机。
- T-Mobile 的 Wi-Fi Calling 主机、IP 段和 GSMT 的 eSIM 下载服务器与 [Ultra Mobile](../ultra-mobile/) 规则相同，两条规则可以单独使用。

## 数据来源

- 官方：[Red Pocket 手动设置页](https://www.redpocket.com/configure-handset)（三张网的 SM-DP+ 地址与 MCC / MNC）、[Red Pocket 帮助中心：eSIM 激活](https://help.redpocket.com/how-to-activate-your-esim)、[Wi-Fi Calling 支持的网络](https://help.redpocket.com/what-is-wifi-calling-and-can-i-use-it-with-my-red-pocket-service)
- Wi-Fi Calling 主机：[河马：美国运营商 Wi-Fi Calling 所需端口和域名](https://www.iamhippo.com/2022-10/1776.html)、[MCNC：Allowing WiFi Calling](https://cne.mcnc.org/posts/allowing-wifi-calling/)；ePDG 主机名按 3GPP TS 23.003 由 MCC / MNC 组成（T-Mobile 310-260，AT&T 310-410、310-280，后两者都指向 epdg.epc.att.net）
- fake-ip 过滤：[OpenClash #3884](https://github.com/vernesong/OpenClash/issues/3884)（fake-ip 下 Wi-Fi Calling 无法连接，加入 `+.pub.3gppnetwork.org` 过滤后解决）、[AT&T：Configure LAN and VPN for AT&T Wi-Fi calling](https://www.att.com/support/article/wireless/KM1114459)（AT&T 官方列出的 ePDG 主机为 `epdg.epc.att.net`）、[Netify：epdg.epc.mnc410.mcc310.pub.3gppnetwork.org](https://www.netify.ai/resources/hostnames/epdg.epc.mnc410.mcc310.pub.3gppnetwork.org)（实际流量中出现的 AT&T 3GPP 名字）
- [Netify](https://www.netify.ai/resources/hostnames/epdg.epc.mnc260.mcc310.pub.3gppnetwork.org)（T-Mobile ePDG 解析出的 IP，人工核对；ePDG 按解析位置返回不同 IP，2026-12 核对均在下面两个网段内）；T-Mobile IP 段：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS21928 宣告的 208.54.0.0/17、208.54.128.0/19；不用 208.54.0.0/16，其中 208.54.192.0/19 登记在 CenturyLink 名下）；[Netify](https://www.netify.ai/resources/hostnames/epdg.epc.att.net)（AT&T ePDG 的 IP 均在 107.122.31.0/24，人工核对）
