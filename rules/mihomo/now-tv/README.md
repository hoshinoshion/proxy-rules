<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Now TV（香港）

香港电讯盈科旗下的收费电视 Now TV 与网上平台 Now E：网页、App 接口、直播与点播

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.nowe.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/now-tv.txt`](../../../data/services/now-tv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 7 |
| **合计** | **7** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [now-tv.yaml](./now-tv.yaml) | classical | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/now-tv/now-tv.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/now-tv/now-tv.yaml) |
| [now-tv_domain.txt](./now-tv_domain.txt) | domain | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/now-tv/now-tv_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/now-tv/now-tv_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  now-tv:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/now-tv/now-tv.yaml
    path: ./rules/now-tv.yaml
    interval: 86400

rules:
  - RULE-SET,now-tv,Now TV（香港）
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  now-tv-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/now-tv/now-tv_domain.txt
    path: ./rules/now-tv_domain.txt
    interval: 86400

rules:
  - RULE-SET,now-tv-domain,Now TV（香港）
```

- 示例里的 `Now TV（香港）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **Now TV、Now E 只允许香港 IP 观看，请把本规则指向香港节点。** 和英国 Sky 旗下的 NOW（原 Now TV）不是同一个服务。
- `now.com` 下还有 Now 新闻（`news.now.com`，在[国际中文媒体](../news-intl-zh/)规则里）和 ViuTV 的接口（`viu.now.com`，在 [ViuTV](../viutv/) 规则里）；它们指向不同节点时，把那两个规则写在本规则前面。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/NowE)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Now E`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/now)（只取流媒体部分，Now 新闻在国际中文媒体规则里）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Now E 地区检测）
- 官方网页版：[www.nowe.com/](https://www.nowe.com/)
