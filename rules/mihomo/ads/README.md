<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 广告

精简广告拦截：主流广告联盟、程序化广告交易平台、移动广告 SDK 与国内常见广告平台

| 项目 | 内容 |
| --- | --- |
| 分类 | 广告 |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 建议策略 | `REJECT` |
| 源文件 | [`data/services/ads.txt`](../../../data/services/ads.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 9 |
| DOMAIN-SUFFIX | 62 |
| **合计** | **71** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [ads.yaml](./ads.yaml) | classical | 71 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ads/ads.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ads/ads.yaml) |
| [ads_domain.txt](./ads_domain.txt) | domain | 71 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ads/ads_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ads/ads_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  ads:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ads/ads.yaml
    path: ./rules/ads.yaml
    interval: 86400

rules:
  - RULE-SET,ads,REJECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  ads-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ads/ads_domain.txt
    path: ./rules/ads_domain.txt
    interval: 86400

rules:
  - RULE-SET,ads-domain,REJECT
```

- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 取舍原则：只收录「整个域名只用于投放广告」的广告平台，按域名整体拦截，共七十多条，对匹配性能几乎没有影响。不收录 Google Analytics、Google Tag Manager、Firebase、友盟、AppsFlyer、Adjust 等统计 / 归因服务，拦截它们容易导致网页白屏、App 登录或深度链接失效。
- 这不是完整的广告过滤列表，无法去除视频网站、社交 App 自带的广告（这些广告与正常内容共用域名，只能靠 MITM 改写去除）。追求更强效果请配合浏览器扩展（如 uBlock Origin）使用。
- 请把本规则放在所有规则的最前面，否则可能被其他规则先匹配（例如 Facebook 规则会先匹配到 `an.facebook.com`）。
- 已知影响：点击 Google 搜索结果里的「赞助商」广告链接、以及部分邮件 / 购物网站里经由 `doubleclick.net` 跳转的广告链接会打不开；部分游戏的「看广告领奖励」功能不可用。遇到问题可在本规则之前用 `DOMAIN` 规则单独放行。

## 数据来源

- 人工挑选，并逐个核对已被 [StevenBlack/hosts](https://github.com/StevenBlack/hosts)、[anti-AD](https://github.com/privacy-protection-tools/anti-AD) 收录；2026-12 起新增条目还要求 [AdGuard DNS filter](https://github.com/AdguardTeam/AdGuardSDNSFilter)（专为 DNS 层拦截整理、会剔除易误伤域名）也收录
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-ads-all)
