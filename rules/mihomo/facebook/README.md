<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Facebook

Facebook 网页、客户端、API 与图片视频 CDN（包含 Messenger）

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.facebook.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 包含 | [Messenger](../messenger/) |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/facebook.txt`](../../../data/services/facebook.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 23 |
| PROCESS-NAME | 6 |
| **合计** | **29** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [facebook.yaml](./facebook.yaml) | classical | 29 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/facebook/facebook.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/facebook/facebook.yaml) |
| [facebook_domain.txt](./facebook_domain.txt) | domain | 23 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/facebook/facebook_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/facebook/facebook_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  facebook:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/facebook/facebook.yaml
    path: ./rules/facebook.yaml
    interval: 86400

rules:
  - RULE-SET,facebook,Facebook
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  facebook-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/facebook/facebook_domain.txt
    path: ./rules/facebook_domain.txt
    interval: 86400

rules:
  - RULE-SET,facebook-domain,Facebook
```

- 示例里的 `Facebook` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta 之前即可。

## 注意事项

- 只收录实际在用的功能性域名，未收录 v2fly 列表中大量仿冒 / 拼写错误 / 停用的品牌保护域名。
- 不含 IP 规则：Facebook、Instagram、WhatsApp 共用 Meta 的同一批服务器 IP，无法按产品区分，需要 IP 规则请使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/facebook)（人工筛选）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `facebook`）
- 官方网页版：[www.facebook.com/](https://www.facebook.com/)（每周审计读取网页及其脚本里引用的域名）
