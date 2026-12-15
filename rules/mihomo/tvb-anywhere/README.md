<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# TVB Anywhere

TVB 面向香港以外地区的 TVB Anywhere（含 TVB Anywhere+）与美国的 encoreTVB：网页、App 接口与视频

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.tvbanywhere.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/tvb-anywhere.txt`](../../../data/services/tvb-anywhere.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 3 |
| **合计** | **4** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [tvb-anywhere.yaml](./tvb-anywhere.yaml) | classical | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tvb-anywhere/tvb-anywhere.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tvb-anywhere/tvb-anywhere.yaml) |
| [tvb-anywhere_domain.txt](./tvb-anywhere_domain.txt) | domain | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tvb-anywhere/tvb-anywhere_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tvb-anywhere/tvb-anywhere_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  tvb-anywhere:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tvb-anywhere/tvb-anywhere.yaml
    path: ./rules/tvb-anywhere.yaml
    interval: 86400

rules:
  - RULE-SET,tvb-anywhere,TVB Anywhere
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  tvb-anywhere-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tvb-anywhere/tvb-anywhere_domain.txt
    path: ./rules/tvb-anywhere_domain.txt
    interval: 86400

rules:
  - RULE-SET,tvb-anywhere-domain,TVB Anywhere
```

- 示例里的 `TVB Anywhere` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **TVB Anywhere 只给香港以外的地区使用**（东南亚、澳洲、北美、欧洲等，各地片库和价格不同），请把本规则指向你的账号所属地区的节点；香港本地请用 [myTV SUPER](../mytv-super/)。encoreTVB 只在美国提供。
- 视频由 Brightcove、JW Player 等共用视频平台播放，这些平台本身不收，只收 TVB 专用的主机。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tvb)（只取 TVB Anywhere、encoreTVB 部分，TVB 官网在国际中文媒体规则里）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/EncoreTVB)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/EncoreTVB.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`TVB Anywhere`、`encoreTVB`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（TVB Anywhere+、encoreTVB 地区检测）
- 官方网页版：[www.tvbanywhere.com/](https://www.tvbanywhere.com/)
