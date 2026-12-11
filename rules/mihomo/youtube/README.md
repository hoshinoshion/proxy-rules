<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# YouTube

YouTube（含 YouTube Music、YouTube Kids、YouTube TV、YouTube Studio）网页、App 接口、图片与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.youtube.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Google](../google/) |
| 源文件 | [`data/services/youtube.txt`](../../../data/services/youtube.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 177 |
| **合计** | **178** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [youtube.yaml](./youtube.yaml) | classical | 178 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/youtube/youtube.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/youtube/youtube.yaml) |
| [youtube_domain.txt](./youtube_domain.txt) | domain | 178 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/youtube/youtube_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/youtube/youtube_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  youtube:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/youtube/youtube.yaml
    path: ./rules/youtube.yaml
    interval: 86400

rules:
  - RULE-SET,youtube,YouTube
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  youtube-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/youtube/youtube_domain.txt
    path: ./rules/youtube_domain.txt
    interval: 86400

rules:
  - RULE-SET,youtube-domain,YouTube
```

- 示例里的 `YouTube` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Google 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Google 之前即可。

## 注意事项

- YouTube Premium、YouTube Music 的可用地区和价格按访问 `www.youtube.com` / App 接口时的 IP 判断：把本规则指向你订阅地区的节点。视频流（`googlevideo.com`）也在本规则里，换节点后播放和页面始终走同一出口。
- **还要同时使用 [Google](../google/) 规则**（或其他让 Google 走代理的规则）：登录（`accounts.google.com`）、`www.google.com`、`gstatic.com`、`googleapis.com` 上的通用接口（如反机器人验证 `jnn-pa.googleapis.com`）、`play.google.com` 日志等由所有 Google 产品共用，只收在 Google 规则里。本规则已被 Google 合集包含，YouTube 想走不同节点时写在 Google 之前。
- Google Drive、Google Photos 里的视频播放也会用到 `googlevideo.com`，YouTube 指向别的节点时这部分视频流也会走那里。
- 收录了 YouTube 的各国家 / 地区域名（如 `youtube.co.jp`，访问后跳转到 `www.youtube.com`）；也收了中国大陆专用的 `ggpht.cn`。没有 IP 规则：YouTube 与其他 Google 服务共用前端服务器，视频缓存节点多在各地运营商机房里，没有专用 IP 段；Google 的自有 IP 段在 Google 合集里。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/youtube)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/YouTube)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/YouTube.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对）
- 社区工具：[yt-dlp](https://github.com/yt-dlp/yt-dlp/tree/master/yt_dlp/extractor/youtube)、[NewPipe Extractor](https://github.com/TeamNewPipe/NewPipeExtractor/blob/dev/extractor/src/main/java/org/schabi/newpipe/extractor/services/youtube/YoutubeParsingHelper.java)（开源 YouTube 客户端 / 下载器用到的接口主机）、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（YouTube Premium 地区检测接口）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Google%20LLC.json)（只取 YouTube 部分）
- 官方网页版：[www.youtube.com](https://www.youtube.com/)（每周审计读取网页及其脚本里引用的域名）
