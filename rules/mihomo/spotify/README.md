<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Spotify

Spotify 网页、客户端、API 与音频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 音乐 |
| 官网 | https://www.spotify.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/spotify.txt`](../../../data/services/spotify.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 6 |
| DOMAIN-SUFFIX | 24 |
| DOMAIN-KEYWORD | 1 |
| PROCESS-NAME | 3 |
| **合计** | **34** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [spotify.yaml](./spotify.yaml) | classical | 34 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/spotify/spotify.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/spotify/spotify.yaml) |
| [spotify_domain.txt](./spotify_domain.txt) | domain | 30 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/spotify/spotify_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/spotify/spotify_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  spotify:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/spotify/spotify.yaml
    path: ./rules/spotify.yaml
    interval: 86400

rules:
  - RULE-SET,spotify,Spotify
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  spotify-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/spotify/spotify_domain.txt
    path: ./rules/spotify_domain.txt
    interval: 86400

rules:
  - RULE-SET,spotify-domain,Spotify
```

- 示例里的 `Spotify` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- Spotify 的 AS8403 目前不宣告任何 IP 段，服务托管在 Google Cloud 与第三方 CDN 上，因此只提供域名规则。
- 包含 Spotify 旗下的播客托管平台 Megaphone（`megaphone.fm`）和 Anchor（`anchor.fm`）：在 Spotify 里收听托管在它们上的节目时，音频从这两个域名下载。其他播客应用收听同样的节目也会命中本规则。
- 含 `spotify` 关键词兜底，用于匹配各地区 CDN 上名字带 spotify 的主机；使用 mihomo domain 规则集时这部分会缺失。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/spotify)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Spotify)
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Spotify.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（交叉核对）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Spotify%20AB.json)
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `spotify`）
- 官方网页版：[open.spotify.com/](https://open.spotify.com/)（每周审计读取网页及其脚本里引用的域名）
