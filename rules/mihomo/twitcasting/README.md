<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# TwitCasting

日本直播平台 TwitCasting（ツイキャス）：网页、App 接口与直播流

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://twitcasting.tv |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/twitcasting.txt`](../../../data/services/twitcasting.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [twitcasting.yaml](./twitcasting.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/twitcasting/twitcasting.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/twitcasting/twitcasting.yaml) |
| [twitcasting_domain.txt](./twitcasting_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/twitcasting/twitcasting_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/twitcasting/twitcasting_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  twitcasting:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/twitcasting/twitcasting.yaml
    path: ./rules/twitcasting.yaml
    interval: 86400

rules:
  - RULE-SET,twitcasting,TwitCasting
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  twitcasting-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/twitcasting/twitcasting_domain.txt
    path: ./rules/twitcasting_domain.txt
    interval: 86400

rules:
  - RULE-SET,twitcasting-domain,TwitCasting
```

- 示例里的 `TwitCasting` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- TwitCasting 没有明显的地区限制，**一般选延迟低的节点即可**（日本节点最稳）。
- 目前没有专门的规则仓库收录 TwitCasting。2026-12-16 补查了官网、帮助页面和网页版脚本，除图片存储外没有发现 `twitcasting.tv` 以外的自有域名。

## 数据来源

- 社区工具：[yt-dlp 的 TwitCasting 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/twitcasting.py)、[streamlink 的 TwitCasting 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/twitcasting.py)
- 官方网页版：[twitcasting.tv/](https://twitcasting.tv/)、[twitcasting.tv/indexsupport.php](https://twitcasting.tv/indexsupport.php)、[en.twitcasting.tv/](https://en.twitcasting.tv/)（并顺着页面链接读帮助、支持设备等子页面）
