<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# TikTok

TikTok 国际版：网页、App 接口、视频 / 图片 CDN、直播、TikTok Shop，以及 TikTok 用到的字节跳动海外基础设施

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.tiktok.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/tiktok.txt`](../../../data/services/tiktok.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 50 |
| DOMAIN-KEYWORD | 1 |
| PROCESS-NAME | 2 |
| **合计** | **57** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [tiktok.yaml](./tiktok.yaml) | classical | 57 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tiktok/tiktok.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tiktok/tiktok.yaml) |
| [tiktok_domain.txt](./tiktok_domain.txt) | domain | 54 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tiktok/tiktok_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tiktok/tiktok_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  tiktok:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tiktok/tiktok.yaml
    path: ./rules/tiktok.yaml
    interval: 86400

rules:
  - RULE-SET,tiktok,TikTok
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  tiktok-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tiktok/tiktok_domain.txt
    path: ./rules/tiktok_domain.txt
    interval: 86400

rules:
  - RULE-SET,tiktok-domain,TikTok
```

- 示例里的 `TikTok` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- TikTok 不对中国大陆 IP 提供服务，请指向海外节点（想看哪个地区的内容就用哪个地区的节点）。
- **与抖音严格分开**：TikTok 和抖音都是字节跳动的，但国内外用的是两套基础设施。本规则只收 TikTok 专用域名和字节跳动的**海外**基础设施（`ibytedtos.com`、`ibyteimg.com`、`ipstatp.com`、`isnssdk.com`、`byteoversea.com` 等，名字多以 `i` 开头或带 `oversea` / `i18n`）；国内基础设施（`snssdk.com`、`pstatp.com`、`byteimg.com`、`bytedance.com`、`zijieapi.com` 等）一律不收，它们在「抖音」规则里。两个规则没有重叠的域名。
- 字节跳动其他海外 App（CapCut、Lemon8 等）也会用到上面这些海外基础设施，会跟着走 TikTok 的节点；CapCut 自己的域名（`capcut.com`）和 Trae、Lark 等不收。
- 含关键词 `-tiktokcdn-com`，匹配 Akamai 等第三方 CDN 上名字形如 `p16-tiktokcdn-com.*` 的主机；使用 mihomo domain 规则集时这部分会缺失。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tiktok)（不收广告、AppsFlyer 归因条目）
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/TikTok.list)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/TikTok)（人工筛选：其中的 `snssdk.com` 是国内接口、`capcut.com`、`trae.ai`、`marscode.com` 是其他产品，未收）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（只取海外部分：它的 tiktok 条目混入了抖音和国内基础设施）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/ByteDance%20Ltd..json)（ByteDance 实体，只取 TikTok 和海外基础设施部分）
- 官方网页版：[www.tiktok.com/explore](https://www.tiktok.com/explore)（每周审计读取网页及其脚本里引用的域名）
