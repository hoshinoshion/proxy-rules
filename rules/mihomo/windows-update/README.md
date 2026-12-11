<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Windows 更新与微软下载

Windows 更新、驱动与 Defender 病毒库更新，传递优化（Delivery Optimization），微软商店与 Xbox 的 App / 游戏下载，Office 安装与更新，Edge 更新，微软下载中心、Windows 镜像、Surface 驱动和 Visual Studio / VS Code 安装包

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://learn.microsoft.com/windows/deployment/do/delivery-optimization-endpoints |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Microsoft](../microsoft/) |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/windows-update.txt`](../../../data/services/windows-update.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 18 |
| DOMAIN-SUFFIX | 7 |
| **合计** | **25** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [windows-update.yaml](./windows-update.yaml) | classical | 25 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/windows-update/windows-update.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/windows-update/windows-update.yaml) |
| [windows-update_domain.txt](./windows-update_domain.txt) | domain | 25 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/windows-update/windows-update_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/windows-update/windows-update_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  windows-update:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/windows-update/windows-update.yaml
    path: ./rules/windows-update.yaml
    interval: 86400

rules:
  - RULE-SET,windows-update,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  windows-update-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/windows-update/windows-update_domain.txt
    path: ./rules/windows-update_domain.txt
    interval: 86400

rules:
  - RULE-SET,windows-update-domain,DIRECT
```

- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Microsoft 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Microsoft 之前即可。

## 注意事项

- **建议直连**：这些下载服务在国内有大量 CDN 节点，直连最快；走代理反而慢，还会白白消耗大量代理流量（系统更新、游戏动辄几个 GB）。
- **要写在其他微软子规则之前**：Xbox 游戏下载在 `xboxlive.com` 下，Office 安装包在 `office.net` 下，和 [Xbox](../xbox/)、[Microsoft 365](../microsoft-365/) 规则重叠。把本规则写在它们前面，Xbox、Microsoft 365 走代理时下载仍然直连。本规则已被 [Microsoft](../microsoft/) 合集包含。
- 只收下载用的具体主机，不收整个 `microsoft.com`、`xboxlive.com`。商店的商品页、登录等接口不在本规则里，随 Microsoft 合集或 Xbox 规则。

## 数据来源

- 官方：微软 [Delivery Optimization 端点](https://learn.microsoft.com/windows/deployment/do/delivery-optimization-endpoints)、[Windows 11 非企业版连接端点](https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions)（「Windows Update」「Microsoft Defender Antivirus」「Xbox Live」各节）、[Microsoft 365 端点](https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7)（Office 安装与更新）
- 国内节点：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/accelerated-domains.china.conf)（在国内有节点、应直连的微软下载主机）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/microsoft)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/domainset/cdn.conf)（交叉核对）
