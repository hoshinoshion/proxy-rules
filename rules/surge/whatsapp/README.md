<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# WhatsApp

WhatsApp 消息、通话、媒体文件与网页版

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.whatsapp.com |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/whatsapp.txt`](../../../data/services/whatsapp.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 4 |
| **合计** | **10** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [whatsapp.list](./whatsapp.list) | RULE-SET | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/whatsapp/whatsapp.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/whatsapp/whatsapp.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/whatsapp/whatsapp.list,WhatsApp
```

> 已使用 Meta 规则时无需再添加本规则。

## 注意事项

- WhatsApp 客户端会访问 `graph.facebook.com`，本规则单独收录了这个域名，只用 WhatsApp 规则也能正常工作。
- 语音、视频通话可能直接连接 Meta 服务器 IP，只用域名规则时通话偶尔会走直连；需要 IP 规则请使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/whatsapp)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Whatsapp)
