<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# NHK

日本 NHK 的网络服务：NHK ONE（2025-10 起取代 NHK+）的同步直播与点播、NHK 官网，以及面向海外的 NHK WORLD-JAPAN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.nhk.jp |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/nhk.txt`](../../../data/services/nhk.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 5 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [nhk.yaml](./nhk.yaml) | classical | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/nhk/nhk.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/nhk/nhk.yaml) |
| [nhk_domain.txt](./nhk_domain.txt) | domain | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/nhk/nhk_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/nhk/nhk_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  nhk:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/nhk/nhk.yaml
    path: ./rules/nhk.yaml
    interval: 86400

rules:
  - RULE-SET,nhk,NHK
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  nhk-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/nhk/nhk_domain.txt
    path: ./rules/nhk_domain.txt
    interval: 86400

rules:
  - RULE-SET,nhk-domain,NHK
```

- 示例里的 `NHK` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **NHK ONE 的直播和点播只允许日本 IP 观看，请把本规则指向日本节点。** NHK WORLD-JAPAN 面向海外、没有地区限制，跟着走日本节点也不影响。
- `nhk` 是 NHK 自有的顶级域名，NHK ONE 的网页在它下面，整个收录。NHK 的域名也在[国际外文媒体](../news-intl/)规则里，两者指向不同节点时把本规则写在前面。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/nhk)
- 社区工具：[yt-dlp 的 NHK 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/nhk.py)
- 产品现状：[ITmedia：NHK ONE 于 10 月 1 日开始](https://www.itmedia.co.jp/pcuser/articles/2507/29/news108.html)
- 官方网页版：[www.nhk.jp/](https://www.nhk.jp/)、[www.nhk.or.jp/](https://www.nhk.or.jp/)、[plus.nhk.jp/](https://plus.nhk.jp/)（并顺着页面链接读帮助、支持设备等子页面）
