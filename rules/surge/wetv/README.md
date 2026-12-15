<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# WeTV

腾讯视频的海外版 WeTV（含并入 WeTV 的 iflix）：网页、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://wetv.vip |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/wetv.txt`](../../../data/services/wetv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 4 |
| PROCESS-NAME | 1 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [wetv.list](./wetv.list) | RULE-SET | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/wetv/wetv.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/wetv/wetv.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/wetv/wetv.list,WeTV
```

- 示例里的 `WeTV` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向你要看的地区的节点**：WeTV 在东南亚等海外地区运营，按 IP 判断地区，片库各不相同，中国大陆不能使用。
- 和中国大陆的[腾讯视频](../tencent-video/)是两个服务；WeTV 播放时也会用到 `video.qq.com` 下的接口，这些主机和腾讯视频共用，留在腾讯视频规则里。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/WeTV)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`WeTV`）
- 社区工具：[yt-dlp 的腾讯视频提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/tencent.py)（WeTV、iflix 接口）
- 官方网页版：[wetv.vip/](https://wetv.vip/)
