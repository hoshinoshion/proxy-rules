<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 国际中文媒体

海外与港澳台的中文新闻媒体和论坛：香港（明报、星岛、香港01、东网、RTHK、TVB、端传媒等）、台湾（中央社、联合报、中时、自由时报、ETtoday、报导者等）、新加坡联合早报、马来西亚星洲，以及美国之音中文、自由亚洲电台、中国数字时代、多维、明镜、博讯、大纪元 / 新唐人 / 希望之声、品葱等

| 项目 | 内容 |
| --- | --- |
| 分类 | 新闻 |
| 官网 | https://www.zaobao.com.sg |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/news-intl-zh.txt`](../../../data/services/news-intl-zh.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 341 |
| **合计** | **344** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [news-intl-zh.yaml](./news-intl-zh.yaml) | classical | 344 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl-zh/news-intl-zh.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/news-intl-zh/news-intl-zh.yaml) |
| [news-intl-zh_domain.txt](./news-intl-zh_domain.txt) | domain | 344 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl-zh/news-intl-zh_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/news-intl-zh/news-intl-zh_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  news-intl-zh:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl-zh/news-intl-zh.yaml
    path: ./rules/news-intl-zh.yaml
    interval: 86400

rules:
  - RULE-SET,news-intl-zh,Chinese News
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  news-intl-zh-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-intl-zh/news-intl-zh_domain.txt
    path: ./rules/news-intl-zh_domain.txt
    interval: 86400

rules:
  - RULE-SET,news-intl-zh-domain,Chinese News
```

- 示例里的 `Chinese News` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 不含流媒体（Now TV、myTV SUPER、TVB Anywhere、四季线上 4gTV、有线 Fantv 等），它们有各自的规则，见[海外流媒体](../streaming-intl/)合集；Now 只收 Now 新闻（`news.now.com`）。`tvb.com` 两边都有，myTV SUPER 要写在本规则前面。
- 按语言划分：中文网站在本规则，其他语言在 [国际外文媒体](../news-intl/)。BBC、德国之声、法广的中文版与外文版同域名，收在国际外文媒体；纽约时报中文网、华尔街日报中文网、美国之音中文有单独域名，收在本规则。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-media)（`category-media` 中的中文媒体：`6park`、`appledaily`、`boxun`、`falungong`、`ftv`、`guo`、`hketgroup`、`icable`、`ltn`、`matters`、`mediachinesegroup`、`myradio`、`now`、`rthk`、`setn`、`singtaonewscorp`、`theinitium`、`tvb`、`udn`、`wantmedia`、`watchout`、`zaobao` 及直接列出的港台媒体，不含 `@cn` 条目）
- [gfwlist](https://github.com/gfwlist/gfwlist)（明镜、多维、万维读者网、争鸣、博谈网等 v2fly 未收录的网站，人工核对）
