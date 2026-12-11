<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 哔哩哔哩国际（BStation）

哔哩哔哩的海外版 Bilibili（bilibili.tv，又称 BStation，由 Bilibili 新加坡运营）：网页、App 接口、视频 / 图片 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.bilibili.tv |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/bilibili-intl.txt`](../../../data/services/bilibili-intl.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 1 |
| **合计** | **9** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [bilibili-intl.list](./bilibili-intl.list) | RULE-SET | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/bilibili-intl/bilibili-intl.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/bilibili-intl/bilibili-intl.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/bilibili-intl/bilibili-intl.list,哔哩哔哩国际（BStation）
```

- 示例里的 `哔哩哔哩国际（BStation）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- BStation 主要面向东南亚等海外地区（泰国、印尼、越南、马来西亚、菲律宾等），番剧等内容按 IP 判断地区，**请把本规则指向你要看的地区的节点**。中国大陆无法正常使用。
- BStation 和中国大陆的哔哩哔哩（`bilibili.com`）是两个服务，账号、内容、接口都不同，大陆主站见「哔哩哔哩」规则（`bilibili`）。2026 年面向全球推出的「bilibili - All Your Fav Videos」App（`com.bilibili.app.in`）是主站的国际版，不是 BStation，也归「哔哩哔哩」规则。
- `bili.com` 是 BStation 网页版引用的接口域名（`api.bili.com` 指向哔哩哔哩自己的 CDN `bilicdn1.com`）。BStation 部分视频也会从 `bilivideo.com` 下的主机（如 `upos-sz-mirroralibstar1.bilivideo.com`）加载，这些主机没有地区限制，跟着「哔哩哔哩」规则走即可。

## 数据来源

- 官方网页版：[www.bilibili.tv/](https://www.bilibili.tv/)（每周审计读取网页及其脚本里引用的域名）
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（Bilibili International）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/BiliBiliIntl)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/BilibiliHMT.list)（只取 BStation 部分，不收其中的 HTTPDNS、DNSPod 等公共服务 IP）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/bilibili)（其中标了 `@!cn` 的海外版域名）
- 社区工具：[yt-dlp 的 BiliIntl 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/bilibili.py)（`api.bilibili.tv`、`passport.bilibili.tv`、`pic.bstarstatic.com` 等）、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（BStation 地区检测用的 `api.bilibili.tv`）
