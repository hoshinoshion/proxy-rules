<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Nintendo

任天堂：Nintendo 账号、Switch / Switch 2 网络服务（eShop、游戏与系统更新下载、Nintendo Switch Online、联机、GameChat、云存档、推送）、3DS / Wii U 商店重新下载、Nintendo Switch Online 等手机 App、My Nintendo Store 与各地区官网、任天堂手机游戏

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://www.nintendo.com |
| 探索时间 | 2026-12-11 |
| 源文件 | [`data/services/nintendo.txt`](../../../data/services/nintendo.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 36 |
| **合计** | **40** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [nintendo.yaml](./nintendo.yaml) | classical | 40 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/nintendo/nintendo.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/nintendo/nintendo.yaml) |
| [nintendo_domain.txt](./nintendo_domain.txt) | domain | 40 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/nintendo/nintendo_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/nintendo/nintendo_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  nintendo:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/nintendo/nintendo.yaml
    path: ./rules/nintendo.yaml
    interval: 86400

rules:
  - RULE-SET,nintendo,Nintendo
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  nintendo-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/nintendo/nintendo_domain.txt
    path: ./rules/nintendo_domain.txt
    interval: 86400

rules:
  - RULE-SET,nintendo-domain,Nintendo
```

- 示例里的 `Nintendo` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- **看情况**：Switch 网络服务在中国大陆一般能直连，但 eShop 打开慢、下载慢、联机 NAT 类型差的情况很常见，这时把本规则指向代理（日本、香港节点延迟较低）。任天堂的下载 CDN 在国内没有节点，所以下载没有单独拆出直连规则：直连下载慢就让下载也走代理。
- **腾讯代理的国行 Switch 网络服务已于 2026 年 5 月 15 日全部停止**（eShop、下载、联机），国行专用域名（`nintendoswitch.cn` 等）不再收录，也没有单独的国行规则。
- 不收宝可梦（The Pokémon Company 是独立公司，`pokemon.com`、Pokémon HOME 等不在本规则里）、Niantic 的 Pikmin Bloom，也不收早年的单款游戏宣传网站（多已停用或跳转到任天堂官网）。联机时玩家之间直接连接的流量没有域名，无法用本规则匹配；任天堂服务器大多在 AWS 等云平台上，没有可用的专用网段，不收 IP。

## 数据来源

- 社区：[SwitchBrew：Domains](https://switchbrew.org/wiki/Domains)（Switch 系统连接的全部服务器及用途）、[kinnay/NintendoClients 服务器列表](https://github.com/kinnay/NintendoClients/wiki/Server-List)（Switch / Switch 2 / 3DS / Wii U 与手机游戏的服务器）、[kinnay/NintendoClients 游戏服务器列表](https://github.com/kinnay/NintendoClients/wiki/Game-Server-List)
- 游戏下载缓存项目：[uklans/cache-domains](https://github.com/uklans/cache-domains/blob/master/nintendo.txt)（LanCache 用来识别任天堂下载流量的域名）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/nintendo)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Nintendo)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Nintendo.list)（只取任天堂官网与服务域名，不收宣传网站和宝可梦）、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`nintendo`）
- [DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar)（Nintendo Co., Ltd. 实体）
- 官方网页版：[www.nintendo.com](https://www.nintendo.com/)、[www.nintendo.co.jp](https://www.nintendo.co.jp/)
