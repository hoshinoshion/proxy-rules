<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 哔哩哔哩

哔哩哔哩（bilibili.com，中国大陆主站）：网页、App 接口、视频 / 图片 CDN、直播、番剧、游戏中心、会员购，含 2026 年重新面向全球推出的「bilibili 国际版」App（与主站同一套内容和服务器），以及旗下哔哩哔哩漫画、猫耳FM

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.bilibili.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/bilibili.txt`](../../../data/services/bilibili.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 49 |
| PROCESS-NAME | 7 |
| **合计** | **57** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [bilibili.yaml](./bilibili.yaml) | classical | 57 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bilibili/bilibili.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bilibili/bilibili.yaml) |
| [bilibili_domain.txt](./bilibili_domain.txt) | domain | 50 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bilibili/bilibili_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bilibili/bilibili_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  bilibili:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bilibili/bilibili.yaml
    path: ./rules/bilibili.yaml
    interval: 86400

rules:
  - RULE-SET,bilibili,哔哩哔哩
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  bilibili-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bilibili/bilibili_domain.txt
    path: ./rules/bilibili_domain.txt
    interval: 86400

rules:
  - RULE-SET,bilibili-domain,哔哩哔哩
```

- 示例里的 `哔哩哔哩` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 哔哩哔哩是国内服务，**一般设为直连**。身在海外的用户可以直接访问主站，但「仅限中国大陆」的番剧、影视需要把本规则指向回国节点。
- **港澳台限定番剧**：番剧、影视的播放接口（`api.bilibili.com/pgc/player/web/playurl` 等）按访问 IP 判断地区，有的限港澳台、有的只限台湾。想看港澳台番剧时，把本规则（临时）指向香港或台湾节点（只限台湾的番剧要用台湾节点）；这时视频会从海外 CDN（如 `upos-hz-mirrorakam.akamaized.net`）加载，速度取决于节点。播放鉴权用的 `api.bilibili.com`、`app.bilibili.com`、`grpc.biliapi.net` 等主机和评论、动态、搜索等所有功能共用，按域名无法只拆出「港澳台部分」，所以不单独做港澳台规则；有的规则仓库（如 ACL4SSR 的 BilibiliHMT）还夹带了阿里云 HTTPDNS、DNSPod 等公共服务的 IP，这里不收。
- 哔哩哔哩的海外版 **Bilibili（bilibili.tv，又称 BStation）** 是另一个服务（东南亚等地运营，账号、内容、接口都不同），见「哔哩哔哩国际（BStation）」规则（`bilibili-intl`）。2026 年 8 月起面向全球推出的「bilibili - All Your Fav Videos」App（Android 包名 `com.bilibili.app.in`）是主站的国际版，内容与主站相同，归本规则。
- 视频 CDN 只收哔哩哔哩自有域名（`bilivideo.com`、`hdslb.com` 等）和明确属于哔哩哔哩的单个主机，不收部分规则仓库里的阿里云、腾讯云、金山云、白山云等第三方共用 CDN 域名和节点主机名（`ourdvsss.com`、`ksyungslb.com`、`smtcdns.net` 等）。
- 哔哩哔哩漫画、猫耳FM 是哔哩哔哩旗下的独立 App，同样是国内服务，一并收在这里。

## 数据来源

- 官方网页版：[www.bilibili.com/](https://www.bilibili.com/)（每周审计读取网页及其脚本里引用的域名）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/BiliBili%20Inc..json)（BiliBili Inc. 实体）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/bilibili)（不收海外版的 `bilibili.tv`、`biliintl.com`）、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（bilibili 条目）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/BiliBili)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Bilibili.list)（人工筛选：第三方 CDN 节点、HTTPDNS 的 IP、第三方网站 `biliplus.com`、已关站的 `mcbbs.net` 未收）
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/domestic.ts)（BILIBILI 部分；其中注明 `biligame.cn`、`bilibilipay.cn`、`bilibilipay.com` 不属于哔哩哔哩，未收）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（大陆 / 港澳台 / 台湾番剧地区检测用的播放接口）、[yt-dlp 的哔哩哔哩提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/bilibili.py)、[streamlink](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/bilibili.py)（直播接口）
