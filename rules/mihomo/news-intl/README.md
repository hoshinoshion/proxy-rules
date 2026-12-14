<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 国际媒体

国际新闻与科技媒体：纽约时报、华尔街日报、华盛顿邮报、BBC、CNN、路透社、美联社、彭博、金融时报、经济学人、卫报、德国之声、法广、半岛电视台、NHK、日经、朝日、自由欧洲电台，以及 The Verge、Wired、Medium、Hacker News 等科技媒体

| 项目 | 内容 |
| --- | --- |
| 分类 | 新闻 |
| 官网 | https://www.nytimes.com |
| 探索时间 | 2026-12-14 |
| 建议策略 | `自建` |
| 源文件 | [`data/services/news-intl.txt`](../../../data/services/news-intl.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 23 |
| DOMAIN-SUFFIX | 1166 |
| **合计** | **1189** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [news-intl.yaml](./news-intl.yaml) | classical | 1189 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl/news-intl.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/news-intl/news-intl.yaml) |
| [news-intl_domain.txt](./news-intl_domain.txt) | domain | 1189 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl/news-intl_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/news-intl/news-intl_domain.txt) |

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
  - RULE-SET,news-intl,自建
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
  - RULE-SET,news-intl-domain,自建
```


## 注意事项

- **为什么单独做**：这些网站在国内大多被墙；部分机场的节点安装脚本（如 InazumaV 版 V2bX-script）默认屏蔽 `nytimes`。付费订阅的媒体还会按 IP 风控登录，固定用自建代理也更稳。示例里的策略组 `自建` 换成你自己指向自建服务器的策略组。
- 按语言划分：中文媒体与国际媒体的中文网（`cn.nytimes.com`、`voachinese.com` 等）在 [海外中文媒体](../news-zh/)；BBC、德国之声、法广的中文版与英文版同域名，收在本规则。
- 按 v2fly 整组收录媒体集团的域名，包括集团旗下的流媒体和其他业务（如 Fox 旗下的 Tubi、NBCUniversal 旗下的 Peacock、新闻集团旗下的 HarperCollins）。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-media)（`category-media` 去掉中文媒体与 `@cn` 条目，含 `category-tech-media`）
