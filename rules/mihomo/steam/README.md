<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Steam

Steam（Valve）：商店、社区与创意工坊、登录与好友聊天、Steam 客户端与手机 App、Steam 直播与 Steam Deck 官网，以及 Valve 自有游戏的官网与联机服务器（CS2、Dota 2 等）

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://store.steampowered.com |
| 探索时间 | 2026-12-11 |
| ASN | AS32590 |
| 源文件 | [`data/services/steam.txt`](../../../data/services/steam.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 10 |
| DOMAIN-SUFFIX | 18 |
| IP-CIDR | 20 |
| IP-CIDR6 | 12 |
| **合计** | **60** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [steam.yaml](./steam.yaml) | classical | 60 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam/steam.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/steam/steam.yaml) |
| [steam_domain.txt](./steam_domain.txt) | domain | 28 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam/steam_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/steam/steam_domain.txt) |
| [steam_ipcidr.txt](./steam_ipcidr.txt) | ipcidr | 32 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam/steam_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/steam/steam_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  steam:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam/steam.yaml
    path: ./rules/steam.yaml
    interval: 86400

rules:
  - RULE-SET,steam,Steam
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  steam-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam/steam_domain.txt
    path: ./rules/steam_domain.txt
    interval: 86400
  steam-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam/steam_ipcidr.txt
    path: ./rules/steam_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,steam-domain,Steam
  - RULE-SET,steam-ipcidr,Steam,no-resolve
```

- 示例里的 `Steam` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- **看情况**：Steam 商店、登录在中国大陆一般能直连；**社区（`steamcommunity.com`）、创意工坊、个人资料和截图常常打不开**，这时把本规则指向代理（香港、日本、新加坡节点都可以）。
- **游戏下载请用 [Steam 游戏下载](../steam-download/) 规则直连**，它要写在本规则**之前**（Steam 客户端更新 `client-update.akamai.steamstatic.com` 也在本规则的 `steamstatic.com` 下）。蒸汽平台和完美世界运营的 CS2 / Dota 2 国服在 [蒸汽平台](../steam-china/) 规则里。
- 本规则含 Valve 自有网段（AS32590），包括 Steam 登录服务器和 Valve 中继网络（SDR）。CS2、Dota 2 等游戏的联机流量会跟着本规则走，本规则指向代理时游戏延迟会受节点影响；只想让社区走代理、游戏直连的话，可以在本规则前加一条 `IP-ASN,32590,DIRECT`（Surge 写 `IP-ASN,32590,DIRECT,no-resolve`）。Valve 在国内的中继节点不在这个网段里，不受影响。
- 不收第三方网站（SteamDB、steamstat.us、Humble Bundle、Fanatical 等），也不收网宿、白山云等 CDN 的别名主机（客户端不会直接访问它们，规则按访问的域名匹配）。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/steam)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Steam)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`steam`）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Steam.list)
- [DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar)（Valve Corp. 实体）
- IP：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS32590 Valve Corporation）
- 官方网页版：[store.steampowered.com](https://store.steampowered.com/)
