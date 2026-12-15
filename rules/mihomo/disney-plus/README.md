<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Disney+

Disney+ 网页、App 接口与视频 CDN（Disney Streaming / BAMTech 基础设施）

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.disneyplus.com |
| 探索时间 | 2026-12-10 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/disney-plus.txt`](../../../data/services/disney-plus.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 6 |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 1 |
| **合计** | **12** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [disney-plus.yaml](./disney-plus.yaml) | classical | 12 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/disney-plus/disney-plus.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/disney-plus/disney-plus.yaml) |
| [disney-plus_domain.txt](./disney-plus_domain.txt) | domain | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/disney-plus/disney-plus_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/disney-plus/disney-plus_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  disney-plus:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/disney-plus/disney-plus.yaml
    path: ./rules/disney-plus.yaml
    interval: 86400

rules:
  - RULE-SET,disney-plus,Disney+
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  disney-plus-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/disney-plus/disney-plus_domain.txt
    path: ./rules/disney-plus_domain.txt
    interval: 86400

rules:
  - RULE-SET,disney-plus-domain,Disney+
```

- 示例里的 `Disney+` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向你订阅 Disney+ 的地区的节点**：Disney+ 按 IP 判断地区，不同地区片库不同，中国大陆不提供服务。美国的 Disney+ App 里已经整合了 Hulu 的内容（2026-12 起 Hulu 直播频道也并入），在 Disney+ App 里看 Hulu 内容要用**美国节点**。
- 只收 Disney+ 的服务域名，不收迪士尼集团的其他网站（主题乐园、商店、ESPN、ABC、国家地理、漫威官网等）；印度的 JioHotstar 是另一个服务，也不收。
- Hulu 在 Disney 基础设施上的播放主机 `hulu.playback.edge.bamgrid.com` 也会被本规则的 `bamgrid.com` 匹配。同时使用 Hulu 规则、并且两者指向不同节点时，请把 `hulu` 规则放在本规则**前面**。
- 未收录 `braze.com`、`conviva.com`、`newrelic.com`、`omtrdc.net`、`demdex.net` 等多家网站共用的第三方统计服务，只收其中 Disney+ 专属的主机（如 `disney.my.sentry.io`、`disney.demdex.net`）。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/disney)（只取 Disney+ 部分：它的 `disney` 包含了整个迪士尼集团）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Disney)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/DisneyPlus.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（人工筛选，不收第三方统计服务）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `disneyplus`，不收其中的 Hotstar、DisneyNOW）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/The%20Walt%20Disney%20Company.json)（只取 Disney+ / Disney Streaming 部分）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（流媒体解锁检测脚本，用到的 Disney+ 地区检测接口 `disney.api.edge.bamgrid.com`）
- 官方网页版：[www.disneyplus.com/](https://www.disneyplus.com/)
