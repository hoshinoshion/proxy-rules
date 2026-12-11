<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Quest

Meta Quest（原 Oculus）头显、Horizon 手机应用、商店与内容下载

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.meta.com/quest/ |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/quest.txt`](../../../data/services/quest.txt) |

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
| [quest.list](./quest.list) | RULE-SET | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/quest/quest.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/quest/quest.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/quest/quest.list,Quest
```

- 示例里的 `Quest` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta 之前即可。

## 注意事项

- Quest 使用 Meta 账号登录，部分账号页面在 `meta.com` 的其他子域上；遇到登录问题请使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/oculus)（人工筛选）
- 官方网页版：[www.meta.com/quest/](https://www.meta.com/quest/)（每周审计读取网页及其脚本里引用的域名）
