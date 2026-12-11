<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# PlayStation

PlayStation Network（PSN）：登录、好友与奖杯、联机、PlayStation Store、PlayStation Plus（含云游戏串流）、PS5 / PS4 主机界面与系统服务、PlayStation App 与官网（含国行官网 zh-hans-cn）

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://www.playstation.com |
| 探索时间 | 2026-12-11 |
| 源文件 | [`data/services/playstation.txt`](../../../data/services/playstation.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 8 |
| **合计** | **8** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [playstation.yaml](./playstation.yaml) | classical | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/playstation/playstation.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/playstation/playstation.yaml) |
| [playstation_domain.txt](./playstation_domain.txt) | domain | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/playstation/playstation_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/playstation/playstation_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  playstation:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/playstation/playstation.yaml
    path: ./rules/playstation.yaml
    interval: 86400

rules:
  - RULE-SET,playstation,PlayStation
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  playstation-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/playstation/playstation_domain.txt
    path: ./rules/playstation_domain.txt
    interval: 86400

rules:
  - RULE-SET,playstation-domain,PlayStation
```

- 示例里的 `PlayStation` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- **看情况**：PSN 在中国大陆一般能直连，但登录、商店页面、好友列表有时加载慢或报错，这时把本规则指向代理。港服、日服、美服账号的商店都在 `store.playstation.com`，按账号地区显示，和节点所在地无关。
- **游戏下载请用 [PlayStation 游戏下载](../playstation-download/) 规则直连**，它要写在本规则**之前**（下载主机也在 `playstation.net` 下）。
- 国行 PS5 / PS4 和其他地区用同一套 PSN 与域名，国行官网是 `www.playstation.com/zh-hans-cn/`，没有单独的国行规则。
- 只收 PlayStation 本身，不收索尼集团其他业务（`sony.com` 等）和索尼旗下的游戏工作室、发行商（Bungie、Sony Pictures 等）。PSN 的服务器大多在 AWS 等云平台上，没有可用的专用网段，不收 IP；联机时玩家之间直接连接的流量没有域名，无法用本规则匹配。

## 数据来源

- 社区：[PS5 Developer Wiki：Online Connections](https://www.psdevwiki.com/ps5/Online_Connections)、[PS4 Developer Wiki：Online Connections](https://www.psdevwiki.com/ps4/Online_Connections)（主机实际连接的服务器；网站拒绝脚本访问，人工核对，不在每周审计里）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/playstation)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PlayStation)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`playstation`）
- 官方网页版：[www.playstation.com](https://www.playstation.com/)
