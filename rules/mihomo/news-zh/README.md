<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 海外中文媒体

海外与港澳台的中文新闻媒体和论坛：香港（明报、星岛、香港01、东网、RTHK、TVB、端传媒等）、台湾（中央社、联合报、中时、自由时报、ETtoday、报导者等）、新加坡联合早报、马来西亚星洲，以及美国之音中文、自由亚洲电台、中国数字时代、多维、明镜、博讯、大纪元 / 新唐人 / 希望之声、品葱等

| 项目 | 内容 |
| --- | --- |
| 分类 | 新闻 |
| 官网 | https://www.zaobao.com.sg |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/news-zh.txt`](../../../data/services/news-zh.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 352 |
| **合计** | **355** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [news-zh.yaml](./news-zh.yaml) | classical | 355 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-zh/news-zh.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/news-zh/news-zh.yaml) |
| [news-zh_domain.txt](./news-zh_domain.txt) | domain | 355 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-zh/news-zh_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/news-zh/news-zh_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  news-zh:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-zh/news-zh.yaml
    path: ./rules/news-zh.yaml
    interval: 86400

rules:
  - RULE-SET,news-zh,海外中文媒体
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  news-zh-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/news-zh/news-zh_domain.txt
    path: ./rules/news-zh_domain.txt
    interval: 86400

rules:
  - RULE-SET,news-zh-domain,海外中文媒体
```

- 示例里的 `海外中文媒体` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 这些网站在国内大多被墙，需要走代理。
- 按语言划分：中文网站收在本规则，英文等其他语言的媒体在 [国际媒体](../news-intl/)。同时有中文版的国际媒体（BBC、德国之声、法广等）中文版和英文版在同一个域名下无法拆开，收在国际媒体；单独有中文站点域名的（纽约时报中文网 `cn.nytimes.com`、华尔街日报中文网 `cn.wsj.com`、美国之音中文 `voachinese.com`、`voacantonese.com`）收在本规则。
- 已停刊媒体（苹果日报、立场新闻等）的域名暂时保留，域名失效后每周审计会自动删除。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-media)（`category-media` 中的中文媒体：`6park`、`appledaily`、`boxun`、`falungong`、`ftv`、`guo`、`hketgroup`、`icable`、`ltn`、`matters`、`mediachinesegroup`、`myradio`、`now`、`rthk`、`setn`、`singtaonewscorp`、`theinitium`、`tvb`、`udn`、`wantmedia`、`watchout`、`zaobao` 及直接列出的港台媒体，不含 `@cn` 条目）
- [gfwlist](https://github.com/gfwlist/gfwlist)（明镜、多维、万维读者网、争鸣、博谈网等 v2fly 未收录的网站，人工核对）
