<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Rockstar Games

Rockstar Games（R 星）：Rockstar 账号与 Social Club、Rockstar Games Launcher、官方商店、GTA Online 与 Red Dead Online 等在线服务、游戏下载与更新，以及旗下的 Cfx.re（FiveM、RedM）

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://www.rockstargames.com |
| 探索时间 | 2026-12-28 |
| ASN | AS46555、AS202021 |
| 源文件 | [`data/services/rockstar-games.txt`](../../../data/services/rockstar-games.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 12 |
| DOMAIN-SUFFIX | 27 |
| IP-CIDR | 5 |
| **合计** | **44** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [rockstar-games.yaml](./rockstar-games.yaml) | classical | 44 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/rockstar-games/rockstar-games.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/rockstar-games/rockstar-games.yaml) |
| [rockstar-games_domain.txt](./rockstar-games_domain.txt) | domain | 39 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/rockstar-games/rockstar-games_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/rockstar-games/rockstar-games_domain.txt) |
| [rockstar-games_ipcidr.txt](./rockstar-games_ipcidr.txt) | ipcidr | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/rockstar-games/rockstar-games_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/rockstar-games/rockstar-games_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  rockstar-games:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/rockstar-games/rockstar-games.yaml
    path: ./rules/rockstar-games.yaml
    interval: 86400

rules:
  - RULE-SET,rockstar-games,Rockstar Games
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  rockstar-games-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/rockstar-games/rockstar-games_domain.txt
    path: ./rules/rockstar-games_domain.txt
    interval: 86400
  rockstar-games-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/rockstar-games/rockstar-games_ipcidr.txt
    path: ./rules/rockstar-games_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,rockstar-games-domain,Rockstar Games
  - RULE-SET,rockstar-games-ipcidr,Rockstar Games,no-resolve
```

- 示例里的 `Rockstar Games` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- **看情况**：能直连时不必代理；启动器登录、Social Club 或 GTA Online 云服务连接不稳定时，再把本规则指向代理。
- **游戏下载没有单独拆成规则**：没有找到 Rockstar 在国内的下载节点。本规则走代理时下载也会走代理，消耗较多流量；想让下载直连，就在本规则之前为 `patches.rockstargames.com`、`gamedownloads.rockstargames.com`、`gamedownloads-rockstargames-com.akamaized.net`，以及 FiveM、RedM 的 `runtime.fivem.net`、`cfx-content.akamaized.net`、`cfx-downloads.akamaized.net` 各加一条直连规则。通过 Steam、Epic Games 购买的游戏，本体由对应平台下载。
- 本规则含 Rockstar 在线服务的自有网段（AS46555、AS202021）。GTA Online 的对局主要是玩家之间直接用 IP 连接，FiveM、RedM 的服务器由各服主自行托管，这些流量不在网段内，无法用本规则匹配。启动器与游戏联机使用 UDP 端口 6672、61455–61458，走代理时节点需要支持 UDP。
- 不收母公司 Take-Two 的其他业务（2K、Zynga 等），只收 Rockstar 商店使用的两个 Take-Two 接口主机。也不收 Xsolla、Stripe、Tebex、Contentful 等多家共用的平台。

## 数据来源

- 官方：[Rockstar Games Launcher 连接故障排除](https://support.rockstargames.com/articles/5TJiNBz5NDPYL638tqDfBk)（联机端口，人工核对）、[Rockstar 支持](https://support.rockstargames.com/)（人工核对）、[citizenfx/fivem](https://github.com/citizenfx/fivem)（FiveM、RedM 官方源代码里的服务器地址）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/rockstar)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Rockstar)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`rockstar_games`）
- 社区：[GameNative](https://github.com/utkarshdalal/GameNative)（开源启动器的 Rockstar 登录与云存档接口）、[Galaxy-Plugin-Rockstar](https://github.com/tylerbrawl/Galaxy-Plugin-Rockstar)（GOG Galaxy 插件，游戏清单地址）、[xiao-mantou/hosts](https://github.com/xiao-mantou/hosts/blob/HEAD/GTAOnline)（GTA Online 使用的主机名）、[trickest/inventory](https://github.com/trickest/inventory/tree/main/Rockstar%20Games)（Rockstar 子域名清单，人工核对）
- 游戏下载缓存项目：[uklans/cache-domains](https://github.com/uklans/cache-domains/blob/master/rockstar.txt)（LanCache 用来识别 Rockstar 下载流量的域名）
- IP：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（Rockstar 在线服务的 RSOE-NA、RSOE-EU）
- 官方网页版：[www.rockstargames.com](https://www.rockstargames.com/)、[store.rockstargames.com](https://store.rockstargames.com/)、[signin.rockstargames.com](https://signin.rockstargames.com/)、[circolocorecords.com](https://circolocorecords.com/)、[fivem.net](https://fivem.net/)、[cfx.re](https://cfx.re/)、[marketplace.cfx.re](https://marketplace.cfx.re/) 等
