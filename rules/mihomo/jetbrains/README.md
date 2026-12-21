<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# JetBrains

JetBrains 合集：官网、JetBrains 账号与授权、IDE 与 Toolbox 下载和更新、插件市场、Code With Me、YouTrack、TeamCity、Qodana、Datalore、Kotlin 与 Ktor 官网、JetBrains Academy、博客与支持中心，含 JetBrains AI

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.jetbrains.com |
| 探索时间 | 2026-12-21 |
| 包含 | [JetBrains AI](../jetbrains-ai/) |
| 源文件 | [`data/services/jetbrains.txt`](../../../data/services/jetbrains.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 5 |
| DOMAIN-SUFFIX | 29 |
| **合计** | **34** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [jetbrains.yaml](./jetbrains.yaml) | classical | 34 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains/jetbrains.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/jetbrains/jetbrains.yaml) |
| [jetbrains_domain.txt](./jetbrains_domain.txt) | domain | 34 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains/jetbrains_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/jetbrains/jetbrains_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  jetbrains:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains/jetbrains.yaml
    path: ./rules/jetbrains.yaml
    interval: 86400

rules:
  - RULE-SET,jetbrains,JetBrains
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  jetbrains-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains/jetbrains_domain.txt
    path: ./rules/jetbrains_domain.txt
    interval: 86400

rules:
  - RULE-SET,jetbrains-domain,JetBrains
```

- 示例里的 `JetBrains` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 本规则包含上表「包含」里所有规则的全部内容，所有产品走同一策略时不用再添加它们；想让某个产品走别的策略，把它的细分规则写在本规则之前。

## 注意事项

- IDE 的授权验证、设置同步（`account.jetbrains.com`）、更新检查与下载（`download.jetbrains.com`、`download-cf.jetbrains.com`）、插件市场（`plugins.jetbrains.com`、`downloads.marketplace.jetbrains.com`）都在 `jetbrains.com` 下。下载走 CloudFront，在中国大陆一般能直连但速度不稳定。
- 中国官网 `jetbrains.com.cn` 和国内下载节点收在 [JetBrains（中国）](../jetbrains-cn/) 规则里，两个规则没有重叠的域名；用了那个规则时要把它写在本规则之前。
- JetBrains 的服务在 AWS、CloudFront 上，自有的 AS209680 没有宣告网段，没有 IP 规则。收录了官网在第三方平台上的专用主机：支持中心的 Zendesk（`jbs.zendesk.com`）、GitHub Pages 文档站（`jetbrains.github.io`）、Sentry 错误上报和 Optimizely 实验配置的专属项目主机，不收这些平台本身；不收 Android Studio、Gradle、Maven 中央仓库等 IDE 会用到的第三方服务。

## 数据来源

- 官方：[Rider 的网络活动](https://www.jetbrains.com/help/rider/Introduction__Network_Activity.html)、[ReSharper 的网络活动](https://www.jetbrains.com/help/resharper/Introduction__Network_Activity.html)、[IDE Services Cloud 网络要求](https://www.jetbrains.com/help/ide-services-cloud/network-access-requirements.html)、[IDE 无法连接 JetBrains 账号](https://support.jetbrains.com/hc/en-us/articles/40502186382738-IDE-Can-t-Connect-to-JetBrains-Account)、[TeamCity Cloud 的地址](https://teamcity-support.jetbrains.com/hc/en-us/articles/360021111039)、[Qodana Cloud](https://www.jetbrains.com/help/qodana/cloud-get-access.html)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/jetbrains)（不带 `@cn` 的条目）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Jetbrains)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/JetBrains.list)（交叉核对）
- 公司应用库：[Netify](https://www.netify.ai/resources/applications/jetbrains)（人工核对）
- 官方网页版：[www.jetbrains.com](https://www.jetbrains.com/)、[kotlinlang.org](https://kotlinlang.org/)
