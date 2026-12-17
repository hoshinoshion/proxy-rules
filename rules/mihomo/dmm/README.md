<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# DMM

DMM 全站：DMM TV、DMM GAMES（含 DMM GAME PLAYER）、电子书、通贩，以及 FANZA（`dmm.co.jp`）；共用 DMM 账号

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.dmm.com |
| 探索时间 | 2026-12-17 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/dmm.txt`](../../../data/services/dmm.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 7 |
| **合计** | **7** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [dmm.yaml](./dmm.yaml) | classical | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dmm/dmm.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/dmm/dmm.yaml) |
| [dmm_domain.txt](./dmm_domain.txt) | domain | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dmm/dmm_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/dmm/dmm_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  dmm:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dmm/dmm.yaml
    path: ./rules/dmm.yaml
    interval: 86400

rules:
  - RULE-SET,dmm,DMM
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  dmm-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dmm/dmm_domain.txt
    path: ./rules/dmm_domain.txt
    interval: 86400

rules:
  - RULE-SET,dmm-domain,DMM
```

- 示例里的 `DMM` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **DMM 的大部分服务只允许日本 IP，请把本规则指向日本节点。**
- **没有拆分 `dmm.com` 和 `dmm.co.jp`**：`dmm.com` 是一般向（DMM TV、游戏、电子书），`dmm.co.jp` 是成人向的 FANZA。两者共用同一个 DMM 账号、登录（`accounts.dmm.com` / `accounts.dmm.co.jp`）和点数，都只允许日本 IP，拆开后只要一边没指向日本节点，登录和购买就会出错。
- 其他规则仓库里的 `api-p.videomarket.jp`（VideoMarket 曾为 DMM TV 提供的接口）2026-12 已经不存在，没有收录。
- 不收 blackmatrix7 里混入的游戏开发商官网（`alicesoft.com`、`akabeesoft*.com` 等）和动态域名服务 `ddo.jp`。个别游戏的服务器只用 IP 或自己的域名（如舰队 Collection），不在本规则里。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/dmm)（含 `dmm-porn`，不收广告条目）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/DMM)（人工筛选）、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（交叉核对）
- 社区工具：[fa0311/DMMGamePlayerFastLauncher](https://github.com/fa0311/DMMGamePlayerFastLauncher)（DMM GAME PLAYER 的开源启动器，用到的登录与游戏接口）、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（DMM、DMM TV 地区检测用的 `api.beacon.dmm.com`）
- 官方网页版：[www.dmm.com](https://www.dmm.com/) 及 DMM TV、GAMES、电子书、PC 游戏、通贩、帮助中心等子服务页面；[FANZA](https://www.dmm.co.jp/top/) 及 FANZA 动画、TV、GAMES、电子书、同人、Live Chat、通贩、[FANZA スタジオ](https://studio.fanza.jp/)、帮助中心
