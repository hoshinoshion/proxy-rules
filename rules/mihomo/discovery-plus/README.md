<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Discovery+

华纳兄弟探索旗下的 Discovery+ 网页、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.discoveryplus.com |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/discovery-plus.txt`](../../../data/services/discovery-plus.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 9 |
| PROCESS-NAME | 1 |
| **合计** | **12** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [discovery-plus.yaml](./discovery-plus.yaml) | classical | 12 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discovery-plus/discovery-plus.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/discovery-plus/discovery-plus.yaml) |
| [discovery-plus_domain.txt](./discovery-plus_domain.txt) | domain | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discovery-plus/discovery-plus_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/discovery-plus/discovery-plus_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  discovery-plus:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discovery-plus/discovery-plus.yaml
    path: ./rules/discovery-plus.yaml
    interval: 86400

rules:
  - RULE-SET,discovery-plus,Discovery+
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  discovery-plus-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discovery-plus/discovery-plus_domain.txt
    path: ./rules/discovery-plus_domain.txt
    interval: 86400

rules:
  - RULE-SET,discovery-plus-domain,Discovery+
```

- 示例里的 `Discovery+` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向你订阅 Discovery+ 的地区的节点**：Discovery+ 按 IP 判断地区。2026 年仍在美国、印度、意大利、瑞典等地单独运营，欧洲多数国家、巴西、加拿大等地已并入 HBO Max（见 [HBO Max](../hbo-max/) 规则）。
- 不收 Discovery 频道官网和其他 App（`discovery.com`、`go.discovery.com` 等），也不收 Verizon 的共用视频平台 `uplynk.com`，以及 New Relic、Blueshift、FreeWheel 等共用统计和广告服务。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/discoveryplus)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/DiscoveryPlus)（人工筛选）
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/DiscoveryPlus.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Discovery+`）、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`discoveryplus`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Discovery+ 地区检测）、[yt-dlp 的 Dplay 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/dplay.py)（各地区网址与接口）
- 产品现状：[Wikipedia：Discovery+](https://en.wikipedia.org/wiki/Discovery%2B)（各地区并入 HBO Max 的时间）
- 官方网页版：[help.discoveryplus.com/](https://help.discoveryplus.com/)（并顺着页面链接读帮助、支持设备等子页面）
