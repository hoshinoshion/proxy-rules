<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Red Pocket

美国虚拟运营商 Red Pocket Mobile：官网、网上营业厅与 App、SIM / eSIM 激活、帮助中心，以及 Wi-Fi Calling 用到的 AT&T、T-Mobile 网关

| 项目 | 内容 |
| --- | --- |
| 分类 | 通信 |
| 官网 | https://www.redpocket.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/redpocket.txt`](../../../data/services/redpocket.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 2 |
| IP-CIDR | 2 |
| **合计** | **8** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [redpocket.yaml](./redpocket.yaml) | classical | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/redpocket/redpocket.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/redpocket/redpocket.yaml) |
| [redpocket_domain.txt](./redpocket_domain.txt) | domain | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/redpocket/redpocket_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/redpocket/redpocket_domain.txt) |
| [redpocket_ipcidr.txt](./redpocket_ipcidr.txt) | ipcidr | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/redpocket/redpocket_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/redpocket/redpocket_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  redpocket:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/redpocket/redpocket.yaml
    path: ./rules/redpocket.yaml
    interval: 86400

rules:
  - RULE-SET,redpocket,Red Pocket
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  redpocket-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/redpocket/redpocket_domain.txt
    path: ./rules/redpocket_domain.txt
    interval: 86400
  redpocket-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/redpocket/redpocket_ipcidr.txt
    path: ./rules/redpocket_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,redpocket-domain,Red Pocket
  - RULE-SET,redpocket-ipcidr,Red Pocket,no-resolve
```

- 示例里的 `Red Pocket` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 官方说明 SIM / eSIM 激活只能在美国进行，激活、转号时请指向美国节点。
- Red Pocket 的 Wi-Fi Calling 只支持 GSMA（AT&T 网络）和 GSMT（T-Mobile 网络），本规则收了这两张网的 ePDG 网关和 E911 地址设置服务器；CDMA（Verizon 网络）不支持 Wi-Fi Calling。
- Wi-Fi Calling 走 UDP 500 / 4500（IPsec），节点需要支持 UDP；第一次开启和填写 E911 地址时需要美国 IP。ePDG 只能靠域名匹配时，需要在 TUN 或 fake-ip 模式下才能匹配到 IPsec 流量；T-Mobile 的 ePDG 另外收了 IP 段。
- T-Mobile 的 Wi-Fi Calling 主机和 IP 段与 [Ultra Mobile](../ultra-mobile/) 规则相同，两条规则可以单独使用。

## 数据来源

- 官方：[Red Pocket 帮助中心：eSIM 激活](https://help.redpocket.com/how-to-activate-your-esim)、[Wi-Fi Calling 支持的网络](https://help.redpocket.com/what-is-wifi-calling-and-can-i-use-it-with-my-red-pocket-service)
- Wi-Fi Calling 主机：[河马：美国运营商 Wi-Fi Calling 所需端口和域名](https://www.iamhippo.com/2022-10/1776.html)、[MCNC：Allowing WiFi Calling](https://cne.mcnc.org/posts/allowing-wifi-calling/)；ePDG 主机名按 3GPP TS 23.003 由 MCC / MNC 组成（T-Mobile 310-260）
- [Netify](https://www.netify.ai/resources/hostnames/epdg.epc.mnc260.mcc310.pub.3gppnetwork.org)（T-Mobile ePDG 解析出的 IP，人工核对）；T-Mobile IP 段：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS21928 宣告的 208.54.0.0/17、208.54.128.0/19）
- 官方网页版：[www.redpocket.com](https://www.redpocket.com/)
