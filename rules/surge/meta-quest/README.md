<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Meta Quest

Meta Quest（原 Oculus）头显、Horizon 手机应用、商店与内容下载

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.meta.com/quest/ |
| 探索时间 | 2026-12-09 |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/meta-quest.txt`](../../../data/services/meta-quest.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 4 |
| PROCESS-NAME | 1 |
| **合计** | **7** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [meta-quest.list](./meta-quest.list) | RULE-SET | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/meta-quest/meta-quest.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/meta-quest/meta-quest.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/meta-quest/meta-quest.list,Meta Quest
```

- 示例里的 `Meta Quest` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta 之前。

## 注意事项

- Quest 使用 Meta 账号登录，部分账号页面在 `meta.com` 的其他子域上；遇到登录问题请使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/oculus)（人工筛选）
- 官方网页版：[www.meta.com/quest/](https://www.meta.com/quest/)
