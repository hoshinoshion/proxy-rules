<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Messenger

Messenger 网页版、客户端与短链

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.messenger.com |
| 被包含于 | [Facebook](../facebook/) |
| 源文件 | [`data/services/messenger.txt`](../../../data/services/messenger.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 3 |
| PROCESS-NAME | 2 |
| **合计** | **5** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [messenger.list](./messenger.list) | RULE-SET | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/messenger/messenger.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/messenger/messenger.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/messenger/messenger.list,Messenger
```

> 已使用 Facebook 规则时无需再添加本规则。

## 注意事项

- Messenger 的消息、图片和通话大量走 `facebook.com`、`fbcdn.net` 等 Facebook 域名，只用本规则通常不够，请同时添加 Facebook 规则（已包含本规则）或使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/messenger)
