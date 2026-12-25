<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 外文 PT 站

外文私有 BT 站（PT 站）的网页与 Tracker：PTP、BTN、HDBits、RED、Orpheus、AnimeBytes、GazelleGames、MyAnonamouse、Bibliotik、TorrentLeech、IPTorrents、FileList、Beyond-HD、Blutopia、AvistaZ 系、nCore、Karagarga 等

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
| DOMAIN-SUFFIX | 373 |
| **合计** | **376** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [pt-intl.list](./pt-intl.list) | RULE-SET | 376 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/pt-intl/pt-intl.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/pt-intl/pt-intl.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/pt-intl/pt-intl.list,PT Intl
```

- 示例里的 `PT Intl` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 含各站的 Tracker，包括独立域名的（如 BTN 的 `landof.tv`、RED 的 `flacsfor.me`）。
- 不少站点对 VPN 和代理有限制，按各站规则选择直连或固定节点。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-pt)（`category-pt` 中的外文站）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PrivateTracker)（`PrivateTracker` 中的外文站与独立 Tracker 域名）
- [Prowlarr/Indexers](https://github.com/Prowlarr/Indexers)（站点定义中的非中文站）
- [PT-depiler](https://github.com/pt-plugins/PT-depiler)（站点定义中的非中文站，以及关站标记）
- [pt-plugins/monitor](https://github.com/pt-plugins/monitor)（站点可用性监控）
