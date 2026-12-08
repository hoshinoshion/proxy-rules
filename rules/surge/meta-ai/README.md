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
| [meta-ai.list](./meta-ai.list) | RULE-SET | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/meta-ai/meta-ai.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/meta-ai/meta-ai.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/meta-ai/meta-ai.list,Meta AI
```

> 已使用 Meta 规则时无需再添加本规则。

## 注意事项

- 在 Facebook、Instagram、WhatsApp 应用内使用 Meta AI 时，请求走的是这些应用自己的域名，由对应规则匹配。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/meta-ai)（人工筛选）
