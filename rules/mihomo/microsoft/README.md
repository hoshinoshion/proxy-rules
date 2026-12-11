<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Microsoft

微软全家合集：微软账号与 Entra ID 登录、微软官网与商店、Windows 系统服务（激活、时间、联网检测、小组件、聚焦）、Edge、MSN、Azure 门户与管理接口、开发者服务（Learn、Visual Studio、VS Code、.NET）、Power Platform 与 Dynamics 365、证书验证，含 Microsoft Copilot、必应、Microsoft 365、OneDrive、Xbox、Windows 更新与微软下载、微软中国

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.microsoft.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 包含 | [微软中国](../microsoft-cn/)、[Windows 更新与微软下载](../windows-update/)、[Microsoft Copilot](../microsoft-copilot/)、[必应](../bing/)、[Microsoft 365](../microsoft-365/)、[OneDrive](../onedrive/)、[Xbox](../xbox/) |
| 建议策略 | `DIRECT` |
| 官方 IP 列表 | [`data/ip/microsoft-365.txt`](../../../data/ip/microsoft-365.txt) |
| 源文件 | [`data/services/microsoft.txt`](../../../data/services/microsoft.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 27 |
| DOMAIN-SUFFIX | 238 |
| IP-CIDR | 9 |
| IP-CIDR6 | 20 |
| **合计** | **294** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [microsoft.yaml](./microsoft.yaml) | classical | 294 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft/microsoft.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft/microsoft.yaml) |
| [microsoft_domain.txt](./microsoft_domain.txt) | domain | 265 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft/microsoft_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft/microsoft_domain.txt) |
| [microsoft_ipcidr.txt](./microsoft_ipcidr.txt) | ipcidr | 29 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft/microsoft_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft/microsoft_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  microsoft:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft/microsoft.yaml
    path: ./rules/microsoft.yaml
    interval: 86400

rules:
  - RULE-SET,microsoft,DIRECT
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  microsoft-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft/microsoft_domain.txt
    path: ./rules/microsoft_domain.txt
    interval: 86400
  microsoft-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft/microsoft_ipcidr.txt
    path: ./rules/microsoft_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,microsoft-domain,DIRECT
  - RULE-SET,microsoft-ipcidr,DIRECT,no-resolve
```

- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **推荐用法：合集直连，需要代理的子规则写在前面。** 微软的大部分服务在中国大陆能直连，Windows 更新、商店、Office 安装包和必应图片在国内都有 CDN 节点，世纪互联运营的 Azure、Microsoft 365 必须直连。
- **推荐顺序**（先匹配先生效）：① 直连、和其他子规则重叠的：[微软中国](../microsoft-cn/)（必应国内版要先于必应国际版）、[Windows 更新与微软下载](../windows-update/)（游戏和 Office 下载要先于 Xbox、Microsoft 365）；② 需要代理：[Microsoft Copilot](../microsoft-copilot/)（大陆不提供），[必应](../bing/)（想用国际版时）；③ 看情况：[Microsoft 365](../microsoft-365/)、[OneDrive](../onedrive/)、[Xbox](../xbox/)，直连不稳定时指向代理，否则不用写；④ 最后写本合集，设为 `DIRECT`。只用合集、全部直连时不用写任何子规则。
- 本规则包含上面所有子规则的全部内容，使用本规则时不需要再单独添加它们（除非要让它们走不同的策略）。**不包含** [GitHub](../github/)（虽然属于微软，但一般要走代理，是独立的服务）、LinkedIn、Minecraft、动视暴雪、Bethesda 等子公司的服务。
- 不收微软云上客户自己的共用主机（`blob.core.windows.net`、`azurewebsites.net`、`azureedge.net`、`azurefd.net`、`cloudapp.net`、`trafficmanager.net` 等，相当于其他网站在用的 CDN 和云服务器），只收其中微软自己用的具体主机。不用微软的 ASN（AS8075 里混着 Azure 客户的 IP）；本合集的 IP 规则只有 Microsoft 365 子规则里的官方网段。不收 v2fly 里只做跳转的活动 / 品牌保护域名（`microsoft.de`、`ie11.com` 等，有几百个）。

## 数据来源

- 官方：[Microsoft 365 URL 和 IP 地址范围](https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7)（Common 一项：登录、证书、共用服务）、[Windows 11 非企业版连接端点](https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions)、[Delivery Optimization 端点](https://learn.microsoft.com/windows/deployment/do/delivery-optimization-endpoints)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/microsoft)（含其 include 的 azure、bing、msn、onedrive、xbox、microsoft-dev、microsoft-pki；不收其 include 的 github 和品牌保护域名。每周审计只取其中的功能性域名，见 `upstreams.json`）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Microsoft)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/microsoft.conf)（交叉核对）
- 国内节点：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/accelerated-domains.china.conf)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/domainset/cdn.conf)
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Microsoft%20Corporation.json)
- 官方网页版：[www.microsoft.com](https://www.microsoft.com/)（每周审计读取网页及其脚本里引用的域名）
