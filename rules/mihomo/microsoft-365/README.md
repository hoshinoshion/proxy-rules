<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Microsoft 365

Microsoft 365（国际版，含个人版与家庭版）：Outlook / Hotmail 邮箱、Word / Excel / PowerPoint 网页版与客户端联网功能、OneNote、Teams（含免费版）、SharePoint 与 OneDrive 商业版、Loop、Sway、To Do、Viva Engage（Yammer），以及微软官方公布的 Exchange、Teams、SharePoint IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.microsoft365.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Microsoft](../microsoft/) |
| 官方 IP 列表 | [`data/ip/microsoft-365.txt`](../../../data/ip/microsoft-365.txt) |
| 源文件 | [`data/services/microsoft-365.txt`](../../../data/services/microsoft-365.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 43 |
| IP-CIDR | 9 |
| IP-CIDR6 | 20 |
| **合计** | **75** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [microsoft-365.yaml](./microsoft-365.yaml) | classical | 75 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-365/microsoft-365.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft-365/microsoft-365.yaml) |
| [microsoft-365_domain.txt](./microsoft-365_domain.txt) | domain | 46 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-365/microsoft-365_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft-365/microsoft-365_domain.txt) |
| [microsoft-365_ipcidr.txt](./microsoft-365_ipcidr.txt) | ipcidr | 29 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-365/microsoft-365_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft-365/microsoft-365_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  microsoft-365:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-365/microsoft-365.yaml
    path: ./rules/microsoft-365.yaml
    interval: 86400

rules:
  - RULE-SET,microsoft-365,Microsoft 365
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  microsoft-365-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-365/microsoft-365_domain.txt
    path: ./rules/microsoft-365_domain.txt
    interval: 86400
  microsoft-365-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-365/microsoft-365_ipcidr.txt
    path: ./rules/microsoft-365_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,microsoft-365-domain,Microsoft 365
  - RULE-SET,microsoft-365-ipcidr,Microsoft 365,no-resolve
```

- 示例里的 `Microsoft 365` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Microsoft 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Microsoft 之前，否则会被它先匹配。

## 注意事项

- **看情况**：Microsoft 365 国际版在中国大陆一般能直连使用，但部分地区 Outlook 收发、Teams 通话不稳定。直连没问题就不用写本规则（[Microsoft](../microsoft/) 合集设直连即可）；不稳定时把本规则写在合集之前，指向代理。Skype 已在 2025 年 5 月停用，旧的 `skype.com` 主机仍被 Teams 使用，所以也收在这里。
- **由世纪互联运营的中国版 Microsoft 365** 用的是另一套域名（`partner.outlook.cn`、`sharepoint.cn` 等），在 [微软中国](../microsoft-cn/) 规则里，必须直连。Microsoft 365 Copilot 在 [Microsoft Copilot](../microsoft-copilot/) 规则里；Office 安装包在 [Windows 更新与微软下载](../windows-update/) 规则里，要让安装包直连就把它写在本规则之前。微软账号登录（`login.live.com`、`login.microsoftonline.com`）是所有微软服务共用的，在 Microsoft 合集里。
- IP 规则 = Microsoft 365 [官方端点接口](https://learn.microsoft.com/en-us/microsoft-365/enterprise/microsoft-365-ip-web-service) 里 Exchange Online（Outlook）、Teams、SharePoint 的网段，每周自动刷新。**Teams 通话、会议的音视频直接连 IP**，靠它匹配。没有收只给邮件服务器之间投递用的 Exchange Online Protection 网段、全微软共用的登录网段，以及微软全球边缘网络的共用任播地址（`13.107.0.0/16`、`150.171.0.0/16`，必应等服务也在用）。

## 数据来源

- 官方：[Microsoft 365 URL 和 IP 地址范围](https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7)（官方端点接口，Exchange、Skype for Business / Teams、SharePoint 与 Common 各项）、[Windows 11 非企业版连接端点](https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions)（「Office」「Teams」「Skype」各节）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/microsoft)（只取 Microsoft 365 相关部分）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Teams)（Teams）、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`microsoft_teams`、`skype`）、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/microsoft.conf)（交叉核对）
- 官方网页版：[outlook.live.com](https://outlook.live.com/)（每周审计读取网页及其脚本里引用的域名）
