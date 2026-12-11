<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Messenger

Messenger 网页版、客户端与短链

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.messenger.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Facebook](../facebook/)、[Meta](../meta/) |
| 源文件 | [`data/services/messenger.txt`](../../../data/services/messenger.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 4 |
| PROCESS-NAME | 2 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [messenger.list](./messenger.list) | RULE-SET | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/messenger/messenger.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/messenger/messenger.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/messenger/messenger.list,Messenger
```

- 示例里的 `Messenger` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Facebook 或 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Facebook 或 Meta 之前即可。

## 注意事项

- Messenger 的消息、图片和通话大量走 `facebook.com`、`fbcdn.net` 等 Facebook 域名，只用本规则通常不够，请同时添加 Facebook 规则（已包含本规则）或使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/messenger)
- 官方网页版：[www.messenger.com/](https://www.messenger.com/)（每周审计读取网页及其脚本里引用的域名）
