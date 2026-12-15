<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Hami Video

台湾中华电信旗下的流媒体 Hami Video（含 hichannel 直播）：网页、App 接口、直播与点播视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://hamivideo.hinet.net |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/hami-video.txt`](../../../data/services/hami-video.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 16 |
| DOMAIN-SUFFIX | 2 |
| DOMAIN-KEYWORD | 1 |
| **合计** | **19** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [hami-video.list](./hami-video.list) | RULE-SET | 19 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/hami-video/hami-video.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/hami-video/hami-video.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/hami-video/hami-video.list,Hami Video
```

- 示例里的 `Hami Video` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **Hami Video 只允许台湾 IP 观看，请把本规则指向台湾节点。**
- Hami Video 都在中华电信的 `hinet.net` 下，只收它专用的主机和 `ott.hinet.net`，另含关键词 `hamivideo`（匹配 `*-hamivideo.cdn.hinet.net` 等视频 CDN 主机，使用 mihomo domain 规则集时这部分会缺失）；不收 `hinet.net` 整个域名。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/hamivideo)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/HamiVideo)
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Hami Video 地区检测）
- 官方网页版：[hamivideo.hinet.net/](https://hamivideo.hinet.net/)
