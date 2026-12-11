<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# WhatsApp

WhatsApp 消息、通话、媒体文件与网页版

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.whatsapp.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/whatsapp.txt`](../../../data/services/whatsapp.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 4 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [whatsapp.yaml](./whatsapp.yaml) | classical | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/whatsapp/whatsapp.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/whatsapp/whatsapp.yaml) |
| [whatsapp_domain.txt](./whatsapp_domain.txt) | domain | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/whatsapp/whatsapp_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/whatsapp/whatsapp_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  whatsapp:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/whatsapp/whatsapp.yaml
    path: ./rules/whatsapp.yaml
    interval: 86400

rules:
  - RULE-SET,whatsapp,WhatsApp
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  whatsapp-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/whatsapp/whatsapp_domain.txt
    path: ./rules/whatsapp_domain.txt
    interval: 86400

rules:
  - RULE-SET,whatsapp-domain,WhatsApp
```

- 示例里的 `WhatsApp` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta 之前即可。

## 注意事项

- WhatsApp 客户端会访问 `graph.facebook.com`，本规则单独收录了这个域名，只用 WhatsApp 规则也能正常工作。
- 语音、视频通话可能直接连接 Meta 服务器 IP，只用域名规则时通话偶尔会走直连；需要 IP 规则请使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/whatsapp)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Whatsapp)
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `whatsapp`）
- 官方网页版：[web.whatsapp.com/](https://web.whatsapp.com/)（每周审计读取网页及其脚本里引用的域名）
