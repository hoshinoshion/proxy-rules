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
| [messenger.yaml](./messenger.yaml) | classical | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/messenger/messenger.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/messenger/messenger.yaml) |
| [messenger_domain.txt](./messenger_domain.txt) | domain | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/messenger/messenger_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/messenger/messenger_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  messenger:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/messenger/messenger.yaml
    path: ./rules/messenger.yaml
    interval: 86400

rules:
  - RULE-SET,messenger,Messenger
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  messenger-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/messenger/messenger_domain.txt
    path: ./rules/messenger_domain.txt
    interval: 86400

rules:
  - RULE-SET,messenger-domain,Messenger
```

- 示例里的 `Messenger` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Facebook 或 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Facebook 或 Meta 之前即可。

## 注意事项

- Messenger 的消息、图片和通话大量走 `facebook.com`、`fbcdn.net` 等 Facebook 域名，只用本规则通常不够，请同时添加 Facebook 规则（已包含本规则）或使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/messenger)
- 官方网页版：[www.messenger.com/](https://www.messenger.com/)（每周审计读取网页及其脚本里引用的域名）
