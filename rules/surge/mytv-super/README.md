<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# myTV SUPER

香港 TVB 旗下的 myTV SUPER：网页、App 接口、直播与点播视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.mytvsuper.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/mytv-super.txt`](../../../data/services/mytv-super.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 2 |
| PROCESS-NAME | 1 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [mytv-super.list](./mytv-super.list) | RULE-SET | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/mytv-super/mytv-super.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/mytv-super/mytv-super.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/mytv-super/mytv-super.list,myTV SUPER
```

- 示例里的 `myTV SUPER` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **myTV SUPER 只允许香港 IP 观看，请把本规则指向香港节点。** 香港以外的观众请用 [TVB Anywhere](../tvb-anywhere/)。
- `tvb.com` 下有 myTV SUPER 用到的接口，同时也是 TVB 官网和新闻，也在[国际中文媒体](../news-intl-zh/)规则里；两者指向不同节点时把本规则写在前面。
- 收录了 myTV SUPER 在 Adobe Analytics、香港环球全域电讯（HGC）CDN 上的专用主机，不收这些平台本身。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/mytvsuper)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/myTVSUPER)
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`myTV Super`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（myTV SUPER 地区检测）
- 官方网页版：[www.mytvsuper.com/](https://www.mytvsuper.com/)
