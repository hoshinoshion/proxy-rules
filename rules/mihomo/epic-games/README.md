<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Epic Games

Epic Games：Epic 账号、Epic Games Store 与启动器、Fortnite（堡垒之夜）、Rocket League（火箭联盟）、Fall Guys（糖豆人）、Epic 在线服务与 Easy Anti-Cheat、Unreal Engine（虚幻引擎）、Fab、MetaHuman、Twinmotion、RealityScan、Quixel、Lore，以及旗下工作室官网

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://www.epicgames.com |
| 探索时间 | 2026-12-28 |
| ASN | AS4356、AS200126、AS207845、AS207870、AS393326、AS395701、AS397645 |
| 源文件 | [`data/services/epic-games.txt`](../../../data/services/epic-games.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 13 |
| DOMAIN-SUFFIX | 44 |
| IP-CIDR | 6 |
| **合计** | **63** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [epic-games.yaml](./epic-games.yaml) | classical | 63 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/epic-games/epic-games.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/epic-games/epic-games.yaml) |
| [epic-games_domain.txt](./epic-games_domain.txt) | domain | 57 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/epic-games/epic-games_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/epic-games/epic-games_domain.txt) |
| [epic-games_ipcidr.txt](./epic-games_ipcidr.txt) | ipcidr | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/epic-games/epic-games_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/epic-games/epic-games_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  epic-games:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/epic-games/epic-games.yaml
    path: ./rules/epic-games.yaml
    interval: 86400

rules:
  - RULE-SET,epic-games,Epic Games
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  epic-games-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/epic-games/epic-games_domain.txt
    path: ./rules/epic-games_domain.txt
    interval: 86400
  epic-games-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/epic-games/epic-games_ipcidr.txt
    path: ./rules/epic-games_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,epic-games-domain,Epic Games
  - RULE-SET,epic-games-ipcidr,Epic Games,no-resolve
```

- 示例里的 `Epic Games` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- **看情况**：Epic 的登录、商店在中国大陆一般能直连，商店页面加载慢或登录报错时再把本规则指向代理。
- **游戏下载请用 [Epic Games 游戏下载](../epic-games-download/) 规则直连**，它要写在本规则**之前**（部分下载主机也在 `epicgames.com` 下）。
- 使用 Epic 在线服务（EOS）和 Easy Anti-Cheat 的第三方游戏也会连接 `epicgames.dev`、`easyanticheat.net` 等域名，这部分流量同样会跟随本规则。
- 本规则含 Epic 自有网段（AS4356 等）。Fortnite 等游戏的对战服务器大多在 AWS 等云平台上，直接用 IP 连接，不在这些网段里，无法用本规则匹配。
- 不收已出售的业务：ArtStation、Sketchfab（2026 年 8 月售予 KitBash）、Bandcamp、SuperAwesome（2023 年剥离，其中儿童账号服务 Kids Web Services 仍属 Epic，已收录）。也不收 Helpshift、hCaptcha、Statuspage 等多家共用的平台，只收 Epic 在第三方平台上的专用主机。

## 数据来源

- 官方：[Epic Games 支持：需要加入白名单的域名](https://www.epicgames.com/help/technical-support-c-36624475/c-Trending_0/which-domains-need-to-be-whitelisted-to-reach-the-epic-servers-a15422130)（网站拒绝脚本访问，人工核对，不在每周审计里）、[Epic Games 产品与业务说明](https://www.epicgames.com/site/ai-info)（人工核对）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/epicgames)（不含 ArtStation、Sketchfab）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Epic)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Epic.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`epic_games`）
- [DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar)（Epic Games, Inc. 实体）、[Netify：Epic Games](https://www.netify.ai/resources/applications/epic-games)（人工核对）
- 社区：[legendary](https://github.com/derrod/legendary)（Epic Games 开源启动器，商店与下载接口）、[rlapi](https://github.com/dank/rlapi)（Rocket League 的 PsyNet 接口）
- IP：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（登记在 Epic Games 名下的 ASN）
- 官方网页版：[www.fab.com](https://www.fab.com/)、[www.realityscan.com](https://www.realityscan.com/)、[metahuman.unrealengine.com](https://metahuman.unrealengine.com/)、[dev.epicgames.com](https://dev.epicgames.com/docs)、[create.fortnite.com](https://create.fortnite.com/)、[www.fallguys.com](https://www.fallguys.com/)、[www.psyonix.com](https://www.psyonix.com/) 等；www.metahuman.com、communities.epicgames.com、lore.org、meshcapade.com 审计读取不了，人工核对
