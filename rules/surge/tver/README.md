<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# TVer

日本民放各台联合的免费网络电视 TVer：网页、App 接口与播放器，含 TVer 运营的奥运转播站

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://tver.jp |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/tver.txt`](../../../data/services/tver.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 3 |
| PROCESS-NAME | 1 |
| **合计** | **4** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [tver.list](./tver.list) | RULE-SET | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/tver/tver.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/tver/tver.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/tver/tver.list,TVer
```

- 示例里的 `TVer` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **TVer 只允许日本 IP 观看，请把本规则指向日本节点。**
- 视频由 Brightcove 共用视频平台播放（`edge.api.brightcove.com`，多家网站共用，按播放者 IP 判断地区），本规则不收。播放时提示地区限制的话，可以另加一条 `DOMAIN,edge.api.brightcove.com` 指向日本节点。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tver)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/TVer)（不收电视资讯站 `dogatch.jp` 等）
- 社区工具：[yt-dlp 的 TVer 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/tver.py)、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（TVer 地区检测）
- 官方网页版：[tver.jp/](https://tver.jp/)
