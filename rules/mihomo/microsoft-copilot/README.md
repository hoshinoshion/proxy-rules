<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Microsoft Copilot

微软 Copilot（个人版网页、App、Windows 与 Edge 里的 Copilot，含 Copilot Vision、语音、图像生成），以及 Microsoft 365 Copilot、Copilot Studio、Security Copilot 和 Microsoft Designer

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://copilot.microsoft.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Microsoft](../microsoft/) |
| 源文件 | [`data/services/microsoft-copilot.txt`](../../../data/services/microsoft-copilot.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 5 |
| DOMAIN-SUFFIX | 9 |
| **合计** | **14** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [microsoft-copilot.yaml](./microsoft-copilot.yaml) | classical | 14 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-copilot/microsoft-copilot.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft-copilot/microsoft-copilot.yaml) |
| [microsoft-copilot_domain.txt](./microsoft-copilot_domain.txt) | domain | 14 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-copilot/microsoft-copilot_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft-copilot/microsoft-copilot_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  microsoft-copilot:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-copilot/microsoft-copilot.yaml
    path: ./rules/microsoft-copilot.yaml
    interval: 86400

rules:
  - RULE-SET,microsoft-copilot,Microsoft Copilot
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  microsoft-copilot-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-copilot/microsoft-copilot_domain.txt
    path: ./rules/microsoft-copilot_domain.txt
    interval: 86400

rules:
  - RULE-SET,microsoft-copilot-domain,Microsoft Copilot
```

- 示例里的 `Microsoft Copilot` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Microsoft 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Microsoft 之前，否则会被它先匹配。

## 注意事项

- **需要代理**：微软官方说明 Copilot 不对中国大陆开放（香港可用），大陆 IP 打开会提示所在地区不可用。指向香港、日本、美国等节点都可以。
- 本规则已被 [Microsoft](../microsoft/) 合集包含。Microsoft 合集建议直连，所以本规则要写在合集**之前**；Microsoft 365 Copilot（`copilot.cloud.microsoft`）也在 [Microsoft 365](../microsoft-365/) 规则的 `cloud.microsoft` 下，用了那条规则时本规则要写在它前面。
- Copilot 的部分接口在必应域名下（`sydney.bing.com`、`edgeservices.bing.com`，Edge 侧边栏的 Copilot 也用它们），已收在本规则里，所以本规则也要写在 [必应](../bing/) 规则之前（必应设直连或走别的节点时才有区别）。Copilot 里的网页搜索结果、图片也会用到 `www.bing.com`、`th.bing.com`，在必应规则里。
- 不收 Copilot 网页用的第三方共用服务（Cloudflare 人机验证、Statsig 等），也不收 `copilot.ai`（另一家公司的产品，与微软无关）。没有单独的 IP 规则：Copilot 跑在微软全球边缘网络上，和必应、Microsoft 365 共用 IP。

## 数据来源

- 官方：微软 [Copilot 支持的地区和语言](https://support.microsoft.com/en-us/Microsoft-Copilot/supported-regions-and-languages-in-microsoft-copilot)（中国大陆不提供）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/bing)（其中「Copilot」一节）、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`copilot`）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Copilot)、[VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/copilot.list)（交叉核对；这两份把 GitHub Copilot、ChatGPT 和第三方服务混在一起，只取微软 Copilot 部分）
