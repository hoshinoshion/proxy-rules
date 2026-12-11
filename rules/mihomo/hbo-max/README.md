<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# HBO Max

HBO Max（2023～2025 年间叫 Max）网页、App 接口与视频 CDN，含 HBO 官网

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.hbomax.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/hbo-max.txt`](../../../data/services/hbo-max.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 11 |
| DOMAIN-SUFFIX | 16 |
| PROCESS-NAME | 1 |
| **合计** | **28** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [hbo-max.yaml](./hbo-max.yaml) | classical | 28 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/hbo-max/hbo-max.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/hbo-max/hbo-max.yaml) |
| [hbo-max_domain.txt](./hbo-max_domain.txt) | domain | 27 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/hbo-max/hbo-max_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/hbo-max/hbo-max_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  hbo-max:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/hbo-max/hbo-max.yaml
    path: ./rules/hbo-max.yaml
    interval: 86400

rules:
  - RULE-SET,hbo-max,HBO Max
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  hbo-max-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/hbo-max/hbo-max_domain.txt
    path: ./rules/hbo-max_domain.txt
    interval: 86400

rules:
  - RULE-SET,hbo-max-domain,HBO Max
```

- 示例里的 `HBO Max` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **请把本规则指向你订阅 HBO Max 的地区的节点**：HBO Max 按 IP 判断地区，账号只能在开通的地区观看。2026 年已覆盖美洲、欧洲大部分国家（含英国、德国、意大利）和亚太多数地区（含香港、台湾、新加坡、日本），中国大陆不提供服务。
- **各地区共用一套基础设施，没有按地区拆分**：Max 时期起，美国和其他地区都走 `hbomax.com` / `max.com` 下的同一套接口（`*.prd.api.hbomax.com`、`*.prd.media.max.com`，按大区分 amer / emea / apac / latam 主机名），HBO Nordic、HBO España 等旧的地区版已经停止，由 HBO Max 取代，不再收录。HBO GO 亚洲的部分接口（`api.hbogoasia.com` 等）2026-12 仍在解析，可能还有电信合作方在用，仍然收录（`api2.hbogoasia.com` 已不存在）；如果你只用 HBO GO 亚洲，同样指向订阅地区的节点。地区只取决于你用的节点。
- 2025 年 7 月 Max 改回 HBO Max，`max.com` 仍是接口和视频 CDN 的域名，两个都要收。`discomax.com` 是华纳兄弟探索（Discovery+ 与 HBO Max 共用平台）的接口域名。
- `warnermediacdn.com` 是华纳集团多个网站共用的 CDN，只收 HBO Max 用到的两个主机。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/hbo)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/HBOUSA)（`HBOUSA`、`HBO`；不收 `HBO` 里混入的香港 Now TV 和 AWS 区域域名）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/HBO.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（交叉核对）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `hbomax`）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Warner%20Bros.%20Discovery%2C%20Inc..json)（只取 HBO / Max 部分）
- 主机名参考（人工查看）：[Netify：hbomax.com](https://www.netify.ai/resources/domains/hbomax.com)、[Netify：max.com](https://www.netify.ai/resources/domains/max.com)（按流量统计的主机名，确认 `max.com` 仍承载视频）
- 官方：[华纳兄弟探索新闻稿](https://press.wbd.com/us/media-release/hbo-max-goes-live-eight-new-countries-including-germany-and-italy-highly-anticipated)（2026 年上线地区）
- 官方网页版：[www.hbomax.com/](https://www.hbomax.com/)（每周审计读取网页及其脚本里引用的域名）
