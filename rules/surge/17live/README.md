<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 17LIVE

直播平台 17LIVE（一起直播，原 17 Media）：网页、App 接口与直播流

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://17.live |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/17live.txt`](../../../data/services/17live.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| PROCESS-NAME | 1 |
| **合计** | **3** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [17live.list](./17live.list) | RULE-SET | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/17live/17live.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/17live/17live.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/17live/17live.list,17LIVE
```

- 示例里的 `17LIVE` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- 17LIVE 主要在台湾、日本、香港等地运营，**一般选延迟低的节点即可**；各地区的主播和活动按账号地区区分。

## 数据来源

- 社区工具：[yt-dlp 的 17LIVE 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/ichinanalive.py)、[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/17live.py)（17LIVE 直播源）
- 官方网页版：[17.live/](https://17.live/)
