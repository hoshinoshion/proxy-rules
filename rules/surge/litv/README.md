<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# LiTV

台湾流媒体 LiTV 立视与旗下的免费平台 Ofiii 欧飞：网页、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.litv.tv |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/litv.txt`](../../../data/services/litv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 8 |
| DOMAIN-SUFFIX | 3 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [litv.list](./litv.list) | RULE-SET | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/litv/litv.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/litv/litv.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/litv/litv.list,LiTV
```

- 示例里的 `LiTV` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **LiTV、Ofiii 只允许台湾 IP 观看，请把本规则指向台湾节点。**
- 视频 CDN 只收 LiTV 专用的主机（中华电信 HiNet CDN、Akamai 上），不收 `hinet.net` 整个域名。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/litv)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/LiTV)
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/LiTV.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`LiTV`）
- 社区工具：[yt-dlp 的 LiTV 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/litv.py)、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（LiTV 地区检测）
- 官方网页版：[www.litv.tv/](https://www.litv.tv/)
