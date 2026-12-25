<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 种子与磁力搜索站

公开的 BT 种子索引与磁力搜索网站：The Pirate Bay、1337x、RuTracker、Nyaa、动漫花园、蜜柑计划、ACG.RIP、萌番组、YTS、EXT、EZTV、LimeTorrents、Knaben、BTDigg 等

| 项目 | 内容 |
| --- | --- |
| 分类 | 下载 |
| 官网 | https://thepiratebay.org |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/torrent-sites.txt`](../../../data/services/torrent-sites.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 135 |
| **合计** | **138** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [torrent-sites.yaml](./torrent-sites.yaml) | classical | 138 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/torrent-sites/torrent-sites.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/torrent-sites/torrent-sites.yaml) |
| [torrent-sites_domain.txt](./torrent-sites_domain.txt) | domain | 138 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/torrent-sites/torrent-sites_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/torrent-sites/torrent-sites_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  torrent-sites:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/torrent-sites/torrent-sites.yaml
    path: ./rules/torrent-sites.yaml
    interval: 86400

rules:
  - RULE-SET,torrent-sites,Torrent Sites
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  torrent-sites-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/torrent-sites/torrent-sites_domain.txt
    path: ./rules/torrent-sites_domain.txt
    interval: 86400

rules:
  - RULE-SET,torrent-sites-domain,Torrent Sites
```

- 示例里的 `Torrent Sites` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 只收网站本身；独立域名的公开 Tracker 在 [公开 Tracker](../public-tracker/)。
- 动漫花园只收具体主机名，`u2.dmhy.org`（U2）在 [中文 PT 站](../pt-zh/)。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/tree/master/data)（`piratebay`、`1337x`、`rutracker`、`nyaa`、`btdig`，以及 `category-entertainment` 里的 `mikanani.me`）
- 各站官网与官方公告的域名（YTS、EXT、EZTV、LimeTorrents、Knaben、ACG.RIP、萌番组），人工整理，参考 [TorrentFreak 2026 年最受欢迎种子站](https://torrentfreak.com/top-torrent-sites/)
- [Prowlarr/Indexers](https://github.com/Prowlarr/Indexers)（站点定义中的公开站）
- [PT-depiler](https://github.com/pt-plugins/PT-depiler)（站点定义中的公开站，以及关站标记）
- [pt-plugins/monitor](https://github.com/pt-plugins/monitor)（站点可用性监控）
