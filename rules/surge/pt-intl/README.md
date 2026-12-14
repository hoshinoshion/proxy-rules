<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 海外 PT 站

海外私有 BT 站（PT 站）的网页与 Tracker：PTP、BTN、HDBits、RED、Orpheus、AnimeBytes、GazelleGames、MyAnonamouse、Bibliotik、TorrentLeech、IPTorrents、FileList、Beyond-HD、Blutopia、AvistaZ 系、nCore、Karagarga 等

| 项目 | 内容 |
| --- | --- |
| 分类 | 下载 |
| 官网 | https://github.com/v2fly/domain-list-community/blob/master/data/category-pt |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/pt-intl.txt`](../../../data/services/pt-intl.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 52 |
| **合计** | **55** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [pt-intl.list](./pt-intl.list) | RULE-SET | 55 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/pt-intl/pt-intl.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/pt-intl/pt-intl.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/pt-intl/pt-intl.list,海外 PT 站
```

- 示例里的 `海外 PT 站` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- **Tracker 也在本规则里**：除了站点域名下的 Tracker，也收了用单独域名的 Tracker（BTN 的 `landof.tv`、RED 的 `flacsfor.me`、Orpheus 的 `opsfet.ch`、TorrentLeech 的 `tleechreload.org`、IPTorrents 的几个 Tracker 主机）。
- 汇报 Tracker 时用的是本规则所指线路的出口 IP。不少海外站对 VPN / 代理有明确规定（有的禁止用代理登录或做种、有的要求先在站内登记 IP），按各站规则选择直连或固定节点；网页打不开时可以只让浏览器走代理、BT 客户端直连。
- 不收成人内容的 PT 站。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-pt)（`category-pt` 中的海外站）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PrivateTracker)（`PrivateTracker` 中的海外站与独立 Tracker 域名）
