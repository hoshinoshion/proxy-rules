<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# OneDrive

OneDrive 个人版：网页版、Windows / Mac / 手机客户端的同步与上传下载、分享链接（1drv.ms）、照片

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://onedrive.live.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Microsoft](../microsoft/) |
| 源文件 | [`data/services/onedrive.txt`](../../../data/services/onedrive.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 10 |
| **合计** | **14** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [onedrive.yaml](./onedrive.yaml) | classical | 14 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/onedrive/onedrive.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/onedrive/onedrive.yaml) |
| [onedrive_domain.txt](./onedrive_domain.txt) | domain | 14 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/onedrive/onedrive_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/onedrive/onedrive_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  onedrive:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/onedrive/onedrive.yaml
    path: ./rules/onedrive.yaml
    interval: 86400

rules:
  - RULE-SET,onedrive,OneDrive
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  onedrive-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/onedrive/onedrive_domain.txt
    path: ./rules/onedrive_domain.txt
    interval: 86400

rules:
  - RULE-SET,onedrive-domain,OneDrive
```

- 示例里的 `OneDrive` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Microsoft 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Microsoft 之前，否则会被它先匹配。

## 注意事项

- **看情况**：OneDrive 个人版在中国大陆直连时好时坏，分享链接 `1drv.ms`、`onedrive.live.com` 时常被 DNS 污染或连不上。直连正常就不用写本规则；打不开或同步很慢时把本规则写在 [Microsoft](../microsoft/) 合集之前，指向代理。本规则已被 Microsoft 合集包含。
- **OneDrive 商业版**（公司或学校账号，`*-my.sharepoint.com`）在 [Microsoft 365](../microsoft-365/) 规则里；世纪互联运营的中国版在 [微软中国](../microsoft-cn/) 规则里。登录用的 `login.live.com` 在 Microsoft 合集里。
- 不收 v2fly 里只做跳转的品牌保护域名（`onedrive.co.uk`、`onedrive.eu` 等）。没有单独的 IP 规则：OneDrive 个人版用微软共用的网段。

## 数据来源

- 官方：[Windows 11 非企业版连接端点](https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions)（「OneDrive」一节）、[Microsoft 365 端点](https://endpoints.office.com/endpoints/worldwide?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7)（SharePoint 一项里的 OneDrive 客户端主机）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/onedrive)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/OneDrive)（交叉核对）
