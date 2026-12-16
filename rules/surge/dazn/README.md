<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# DAZN

体育流媒体 DAZN：网页、App 接口、直播与点播视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.dazn.com |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/dazn.txt`](../../../data/services/dazn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 11 |
| DOMAIN-KEYWORD | 1 |
| PROCESS-NAME | 1 |
| **合计** | **15** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [dazn.list](./dazn.list) | RULE-SET | 15 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/dazn/dazn.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/dazn/dazn.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/dazn/dazn.list,DAZN
```

- 示例里的 `DAZN` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向你订阅 DAZN 的地区的节点**：DAZN 按国家销售，赛事转播权和价格各不相同（如 DAZN 日本），按 IP 判断地区。澳大利亚的 Foxtel、Kayo 虽然 2025 年被 DAZN 收购，仍是单独的服务，见 [Foxtel](../foxtel/) 规则。
- 收录了 DAZN 在 Akamai、CloudFront 等 CDN 上的专用主机，以及关键词 `voddazn`（匹配名字带 voddazn 的点播 CDN 主机，使用 mihomo domain 规则集时这部分会缺失）；不收 Sentry、Kochava、Optimizely、Intercom 等共用服务。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/dazn)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/DAZN)（人工筛选）
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/DAZN.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`DAZN`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（DAZN 地区检测）
- 官方网页版：[www.dazn.com/](https://www.dazn.com/)（并顺着页面链接读帮助、支持设备等子页面）
