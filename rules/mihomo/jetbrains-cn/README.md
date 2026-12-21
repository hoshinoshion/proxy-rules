<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# JetBrains（中国）

JetBrains 中国大陆官网 jetbrains.com.cn：中文官网与文档、中国区账号、IDE 与插件国内下载节点、中国大陆的 JetBrains AI

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.jetbrains.com.cn |
| 探索时间 | 2026-12-21 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/jetbrains-cn.txt`](../../../data/services/jetbrains-cn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [jetbrains-cn.yaml](./jetbrains-cn.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains-cn/jetbrains-cn.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/jetbrains-cn/jetbrains-cn.yaml) |
| [jetbrains-cn_domain.txt](./jetbrains-cn_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains-cn/jetbrains-cn_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/jetbrains-cn/jetbrains-cn_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  jetbrains-cn:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains-cn/jetbrains-cn.yaml
    path: ./rules/jetbrains-cn.yaml
    interval: 86400

rules:
  - RULE-SET,jetbrains-cn,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  jetbrains-cn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/jetbrains-cn/jetbrains-cn_domain.txt
    path: ./rules/jetbrains-cn_domain.txt
    interval: 86400

rules:
  - RULE-SET,jetbrains-cn-domain,DIRECT
```


## 注意事项

- **一般设为直连**：`jetbrains.com.cn` 有 ICP 备案，下载节点（`download-cdn.jetbrains.com.cn`）在中国电信、联通机房，走代理反而慢。中国大陆的 JetBrains AI（`api.ai.jetbrains.com.cn`）也在这里。
- **要写在 [JetBrains](../jetbrains/) 规则之前**：`cdn.jetbrains.com` 是国内节点，在 `jetbrains.com` 下，写在前面才能让它直连。

## 数据来源

- 官方：[Rider 的网络活动](https://www.jetbrains.com.cn/en-us/help/rider/Introduction__Network_Activity.html)（中国区 AI 接口）、[IDE Services Cloud 网络要求](https://www.jetbrains.com.cn/en-us/help/ide-services-cloud/network-access-requirements.html)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/jetbrains)（带 `@cn` 的条目）
- 主机位置：[Netify](https://www.netify.ai/resources/hostnames/download-cdn.jetbrains.com.cn)（人工核对）
- 官方网页版：[www.jetbrains.com.cn](https://www.jetbrains.com.cn/)
