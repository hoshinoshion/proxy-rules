<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 局域网

局域网与本机地址：私有 IP 段、本机回环、组播等不在公网路由的地址，localhost、.local、.lan、home.arpa 等本地域名，各品牌路由器的管理页域名，以及解析到本机或局域网的服务域名（Plex、Tailscale、QQ/微信本地登录等）

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml |
| 探索时间 | 2026-12-17 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/lan.txt`](../../../data/services/lan.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 24 |
| DOMAIN-SUFFIX | 24 |
| IP-CIDR | 16 |
| IP-CIDR6 | 12 |
| **合计** | **76** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [lan.yaml](./lan.yaml) | classical | 76 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lan/lan.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/lan/lan.yaml) |
| [lan_domain.txt](./lan_domain.txt) | domain | 48 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lan/lan_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/lan/lan_domain.txt) |
| [lan_ipcidr.txt](./lan_ipcidr.txt) | ipcidr | 28 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lan/lan_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/lan/lan_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  lan:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lan/lan.yaml
    path: ./rules/lan.yaml
    interval: 86400

rules:
  - RULE-SET,lan,DIRECT
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  lan-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lan/lan_domain.txt
    path: ./rules/lan_domain.txt
    interval: 86400
  lan-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lan/lan_ipcidr.txt
    path: ./rules/lan_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,lan-domain,DIRECT
  - RULE-SET,lan-ipcidr,DIRECT,no-resolve
```


## 注意事项

- 建议直连，并写在所有规则的最前面。
- mihomo 自带 `GEOIP,LAN`，Surge 自带 `RULE-SET,LAN`，两者只匹配 IP。本规则另外包含本地域名和路由器管理页域名，可以替代它们，也可以一起使用。
- IP 规则带 `no-resolve`。如果需要让解析到局域网 IP 的自有域名（如 `nas.example.com`）也走直连，可在规则末尾、兜底规则之前另加一条不带 `no-resolve` 的 `GEOIP,LAN,DIRECT`。
- `198.18.0.0/15` 也是 mihomo 与 Surge fake-ip 的默认地址池。fake-ip 模式下连接按还原后的域名匹配，不受影响。
- 路由器管理页域名（如 routerlogin.net、miwifi.com）在公网上也是厂商官网，只收精确域名，不收整个后缀。

## 数据来源

- [IANA IPv4 特殊用途地址登记表](https://www.iana.org/assignments/iana-ipv4-special-registry/iana-ipv4-special-registry.xhtml)、[IPv6 特殊用途地址登记表](https://www.iana.org/assignments/iana-ipv6-special-registry/iana-ipv6-special-registry.xhtml)（「不可全球路由」的地址段）
- [IANA 特殊用途域名登记表](https://www.iana.org/assignments/special-use-domain-names/special-use-domain-names.xhtml)（RFC 2606、6761、6762、8375）、[ICANN 关于 .internal 的决议](https://www.icann.org/en/public-comment/proceeding/proposed-top-level-domain-string-for-private-use-24-01-2024)
- 路由器厂商官方文档：[NETGEAR](https://kb.netgear.com/27199/I-can-t-access-my-router-what-do-I-do)、[NETGEAR 商用](https://www.netgear.com/business/services/aplogincom/)、[TP-Link](https://www.tp-link.com/support/faq/1170/)、[华硕](https://www.asus.com/support/FAQ/1005263/)、[小米](https://www1.miwifi.com/miwifi_faq.html)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/private)（`private`）
- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geoip/private.list)、[Loyalsoldier/geoip](https://github.com/Loyalsoldier/geoip/blob/release/text/private.txt)（`private` IP 段，与 mihomo `GEOIP,LAN` 同源）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Lan)（`Lan`）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/LocalAreaNetwork.list)（`LocalAreaNetwork`）（交叉核对）
