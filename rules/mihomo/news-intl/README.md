<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 国际外文媒体

中文以外的国际新闻与科技媒体：纽约时报、华尔街日报、华盛顿邮报、BBC、CNN、路透社、美联社、彭博、金融时报、经济学人、卫报、德国之声、法广、半岛电视台、NHK、日经、朝日、自由欧洲电台，以及 The Verge、Wired、Medium、Hacker News 等科技媒体

| 项目 | 内容 |
| --- | --- |
| 分类 | 新闻 |
| 官网 | https://www.nytimes.com |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/news-intl.txt`](../../../data/services/news-intl.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 7 |
| DOMAIN-SUFFIX | 1140 |
| **合计** | **1147** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [news-intl.yaml](./news-intl.yaml) | classical | 1147 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl/news-intl.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/news-intl/news-intl.yaml) |
| [news-intl_domain.txt](./news-intl_domain.txt) | domain | 1147 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl/news-intl_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/news-intl/news-intl_domain.txt) |
| [news-intl_domain.mrs](./news-intl_domain.mrs) | domain（mrs） | 1147 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl/news-intl_domain.mrs) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/news-intl/news-intl_domain.mrs) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  news-intl:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl/news-intl.yaml
    path: ./rules/news-intl.yaml
    interval: 86400

rules:
  - RULE-SET,news-intl,International News
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  news-intl-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl/news-intl_domain.txt
    path: ./rules/news-intl_domain.txt
    interval: 86400

rules:
  - RULE-SET,news-intl-domain,International News
```

也可以用 mrs 二进制格式（内容与 txt 相同，体积更小、加载更快）：把 `format` 改成 `mrs`，链接和路径里的 `.txt` 换成 `.mrs`。

- 示例里的 `International News` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 中文媒体在 [国际中文媒体](../news-intl-zh/)。
- 按 v2fly 整组收录媒体集团的域名，但不含旗下的流媒体（Paramount+、Peacock、Tubi、FOX、Globoplay、9Now、Foxtel 等）和 BBC iPlayer 的英国视频流主机，它们有各自的规则，见[海外流媒体](../streaming-intl/)合集。BBC iPlayer 的网页和新闻同在 `bbc.co.uk`，仍随本规则；`fox.com`、`cbsi.com`、`nine.com.au`、`globo.com`、NHK 等少数域名两边都有，流媒体规则要写在本规则前面。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-media)（`category-media` 去掉中文媒体与 `@cn` 条目，含 `category-tech-media`）
