<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# JetBrains AI

JetBrains AI 的模型接口（AI Assistant、IDE 内的 AI 聊天与补全）、Junie 编码智能体（含 Junie CLI）、JetBrains Air（Air 桌面应用、Air 网页版与云端任务）

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://www.jetbrains.com/ai/ |
| 探索时间 | 2026-12-21 |
| 被包含于 | [JetBrains](../jetbrains/) |
| 源文件 | [`data/services/jetbrains-ai.txt`](../../../data/services/jetbrains-ai.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 9 |
| **合计** | **10** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [jetbrains-ai.yaml](./jetbrains-ai.yaml) | classical | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains-ai/jetbrains-ai.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/jetbrains-ai/jetbrains-ai.yaml) |
| [jetbrains-ai_domain.txt](./jetbrains-ai_domain.txt) | domain | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains-ai/jetbrains-ai_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/jetbrains-ai/jetbrains-ai_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  jetbrains-ai:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains-ai/jetbrains-ai.yaml
    path: ./rules/jetbrains-ai.yaml
    interval: 86400

rules:
  - RULE-SET,jetbrains-ai,JetBrains AI
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  jetbrains-ai-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains-ai/jetbrains-ai_domain.txt
    path: ./rules/jetbrains-ai_domain.txt
    interval: 86400

rules:
  - RULE-SET,jetbrains-ai-domain,JetBrains AI
```

- 示例里的 `JetBrains AI` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 JetBrains 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 JetBrains 之前。

## 注意事项

- JetBrains AI 只在[服务地区](https://www.jetbrains.com/legal/docs/terms/jetbrains-ai/service-territory/)内可用，中国大陆、香港和俄罗斯不在其中，请把本规则指向支持的地区的节点。中国大陆的 JetBrains AI 用 `api.ai.jetbrains.com.cn`，收在 [JetBrains（中国）](../jetbrains-cn/) 规则里。
- **还要让 JetBrains 主站能正常访问**：登录与授权（`account.jetbrains.com`、`oauth.account.jetbrains.com`）和 AI 配置文件（`www.jetbrains.com/config/`）在 `jetbrains.com` 下，只收在 [JetBrains](../jetbrains/) 规则里。
- 收录了 Air 连接器网关在 Merge 上的专用主机（`ah-api-jetbrains-euw1.merge.dev`），不收 Merge 平台本身。

## 数据来源

- 官方：[Rider 的网络活动](https://www.jetbrains.com/help/rider/Introduction__Network_Activity.html)、[ReSharper 的网络活动](https://www.jetbrains.com/help/resharper/Introduction__Network_Activity.html)（AI Assistant 的接口）、[JetBrains Air 云端环境的网络访问](https://www.jetbrains.com/help/air/environment-network-access.html)（JetBrains AI 与 Air 服务的域名）、[Junie 自定义代理](https://junie.jetbrains.com/docs/custom-proxies.html)、[Junie CLI](https://junie.jetbrains.com/docs/junie-cli.html)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/jetbrains-ai)
- [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/jetbrains-ai.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)（交叉核对）
