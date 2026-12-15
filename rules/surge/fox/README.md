<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# FOX 流媒体

福克斯旗下的流媒体 App 与网页：FOX One、FOX 网页版与 App（原 FOX Now）、Fox Nation、FOX Sports、Fox News / Fox Business 直播（Fox News Go 等），以及 Fox Soccer Plus

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.foxone.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/fox.txt`](../../../data/services/fox.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 15 |
| **合计** | **16** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [fox.list](./fox.list) | RULE-SET | 16 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/fox/fox.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/fox/fox.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/fox/fox.list,FOX 流媒体
```

- 示例里的 `FOX 流媒体` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **FOX 的流媒体只在美国提供，请把本规则指向美国节点。**
- `fox.com` 也在[国际外文媒体](../news-intl/)规则里；两者指向不同节点时把本规则写在前面。免费流媒体 Tubi 同属福克斯，见 [Tubi](../tubi/) 规则。
- 不收 Verizon 的共用视频平台 `uplynk.com`，只收 FOX 专用的主机。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/FOXNOW)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Fox Now`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/fox)（只取 Fox Nation、Fox News Go、FOX Sports Go 等流媒体域名，新闻网站在国际外文媒体规则里）
- 社区工具：[yt-dlp 的 FOX 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/fox.py)、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（FOX 地区检测）
- 产品现状：[FOX One 上线公告](https://www.tvtechnology.com/news/fox-officially-launches-fox-one)（2025-08）
- 官方网页版：[www.foxone.com/](https://www.foxone.com/)
