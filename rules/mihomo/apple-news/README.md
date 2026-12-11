<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Apple News

Apple News（含 Apple News+、apple.news 分享链接）的内容、搜索与统计接口，以及判断所在地区的定位接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.apple.com/apple-news/ |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 源文件 | [`data/services/apple-news.txt`](../../../data/services/apple-news.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 7 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **8** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [apple-news.yaml](./apple-news.yaml) | classical | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-news/apple-news.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-news/apple-news.yaml) |
| [apple-news_domain.txt](./apple-news_domain.txt) | domain | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-news/apple-news_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-news/apple-news_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  apple-news:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-news/apple-news.yaml
    path: ./rules/apple-news.yaml
    interval: 86400

rules:
  - RULE-SET,apple-news,Apple News
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  apple-news-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-news/apple-news_domain.txt
    path: ./rules/apple-news_domain.txt
    interval: 86400

rules:
  - RULE-SET,apple-news-domain,Apple News
```

- 示例里的 `Apple News` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Apple 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Apple 之前，否则会被它先匹配。

## 注意事项

- **需要代理**：Apple News 只在美国、英国、加拿大、澳大利亚开放，打开时会通过 `gspe1-ssl.ls.apple.com` 按 IP 判断所在地区，大陆 IP 直接显示不可用。把本规则指向这四个地区之一的节点，同时设备的「地区」也要设成这些国家。
- `gspe1-ssl.ls.apple.com` 是 Apple 按 IP 判断所在地区的公共接口，[Apple Intelligence](../apple-intelligence/) 也会用它，两个规则都收录了，以写在前面的规则为准，建议这两个规则指向同一地区的节点。
- 本规则已被 [Apple](../apple/) 合集包含。Apple 合集通常设为直连，本规则要写在 Apple 合集**之前**才会生效。文章图片和视频多从 `news-assets.apple.com` 加载，也在本规则里。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/AppleNews)（含其 AppleMedia、AppleProxy 里的 News 主机）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/AppleNews.list)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/apple)（`apple.news`）
- 地区检测：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（用 `gspe1-ssl.ls.apple.com/pep/gcc` 检测 Apple 判断的地区）
