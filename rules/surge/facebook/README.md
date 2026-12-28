<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Facebook

Facebook 网页、客户端、API 与图片视频 CDN（包含 Messenger）

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.facebook.com |
| 探索时间 | 2026-12-09 |
| 包含 | [Messenger](../messenger/) |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/facebook.txt`](../../../data/services/facebook.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 24 |
| PROCESS-NAME | 6 |
| **合计** | **31** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [facebook.list](./facebook.list) | RULE-SET | 31 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/facebook/facebook.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/facebook/facebook.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/facebook/facebook.list,Facebook
```

- 示例里的 `Facebook` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 本规则包含上表「包含」里所有规则的全部内容，所有产品走同一策略时不用再添加它们；想让某个产品走别的策略，把它的细分规则写在本规则之前。
- 已使用 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta 之前。

## 注意事项

- 只收录实际在用的功能性域名，未收录 v2fly 列表中大量仿冒 / 拼写错误 / 停用的品牌保护域名。
- 不含 IP 规则：Facebook、Instagram、WhatsApp 共用 Meta 的同一批服务器 IP，无法按产品区分，需要 IP 规则请使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/facebook)（人工筛选）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `facebook`）
- 官方网页版：[www.facebook.com/](https://www.facebook.com/)
