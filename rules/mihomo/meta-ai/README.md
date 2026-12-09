<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Meta AI

Meta AI 助手、Llama 官网与 AI 生成内容 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.meta.ai |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/meta-ai.txt`](../../../data/services/meta-ai.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 4 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [meta-ai.yaml](./meta-ai.yaml) | classical | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/meta-ai/meta-ai.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/meta-ai/meta-ai.yaml) |
| [meta-ai_domain.txt](./meta-ai_domain.txt) | domain | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/meta-ai/meta-ai_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/meta-ai/meta-ai_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  meta-ai:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/meta-ai/meta-ai.yaml
    path: ./rules/meta-ai.yaml
    interval: 86400

rules:
  - RULE-SET,meta-ai,Meta AI
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  meta-ai-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/meta-ai/meta-ai_domain.txt
    path: ./rules/meta-ai_domain.txt
    interval: 86400

rules:
  - RULE-SET,meta-ai-domain,Meta AI
```

- 示例里的 `Meta AI` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta 之前即可。

## 注意事项

- 在 Facebook、Instagram、WhatsApp 应用内使用 Meta AI 时，请求走的是这些应用自己的域名，由对应规则匹配。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/meta-ai)（人工筛选）
