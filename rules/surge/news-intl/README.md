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
| DOMAIN | 22 |
| DOMAIN-SUFFIX | 1166 |
| **合计** | **1188** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [news-intl.list](./news-intl.list) | RULE-SET | 1188 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/news-intl/news-intl.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/news-intl/news-intl.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/news-intl/news-intl.list,国际外文媒体
```

- 示例里的 `国际外文媒体` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 中文媒体在 [国际中文媒体](../news-intl-zh/)。
- 按 v2fly 整组收录媒体集团的域名，包括旗下的流媒体等业务（如 Tubi、Peacock）。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-media)（`category-media` 去掉中文媒体与 `@cn` 条目，含 `category-tech-media`）
