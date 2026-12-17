<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Tubi

福克斯旗下的免费流媒体 Tubi：网页、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://tubitv.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/tubi.txt`](../../../data/services/tubi.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 1 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [tubi.list](./tubi.list) | RULE-SET | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/tubi/tubi.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/tubi/tubi.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/tubi/tubi.list,Tubi
```

- 示例里的 `Tubi` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向 Tubi 提供服务的地区的节点**：Tubi 免费观看，但只在美国、加拿大、墨西哥、英国、澳大利亚、新西兰和拉美部分国家提供，按 IP 判断地区，片库各不相同。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tubi)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Tubi TV`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Tubi 地区检测）、[yt-dlp 的 Tubi 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/tubitv.py)
- 官方网页版：[tubitv.com/](https://tubitv.com/)
