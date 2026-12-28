<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 海外流媒体

海外（含港澳台）视频流媒体与直播平台合集：本仓库所有需要代理的流媒体与直播规则

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.netflix.com |
| 探索时间 | 2026-12-15 |
| 包含 | [Netflix](../netflix/)、[Disney+](../disney-plus/)、[HBO Max](../hbo-max/)、[Prime Video](../prime-video/)、[Hulu（美国）](../hulu/)、[Hulu（日本）](../hulu-jp/)、[Apple TV](../apple-tv/)、[YouTube](../youtube/)、[Viu](../viu/)、[ViuTV](../viutv/)、[巴哈姆特](../bahamut/)、[DMM](../dmm/)、[哔哩哔哩国际版（BStation）](../bilibili-intl/)、[Paramount+](../paramount-plus/)、[Peacock](../peacock/)、[Tubi](../tubi/)、[Pluto TV](../pluto-tv/)、[Discovery+](../discovery-plus/)、[FOX 流媒体](../fox/)、[Crunchyroll](../crunchyroll/)、[DAZN](../dazn/)、[爱奇艺国际版（iQIYI）](../iqiyi-intl/)、[WeTV](../wetv/)、[BBC iPlayer](../bbc-iplayer/)、[ITVX](../itvx/)、[Channel 4](../channel-4/)、[hayu](../hayu/)、[ABEMA](../abema/)、[TVer](../tver/)、[U-NEXT](../u-next/)、[niconico](../niconico/)、[NHK](../nhk/)、[myTV SUPER](../mytv-super/)、[TVB Anywhere](../tvb-anywhere/)、[Now TV（香港）](../now-tv/)、[有线 Fantv](../fantv/)、[KKTV](../kktv/)、[LiTV](../litv/)、[friDay 影音](../friday-video/)、[四季线上 4gTV](../4gtv/)、[Hami Video](../hami-video/)、[9Now](../9now/)、[Foxtel](../foxtel/)、[Stan](../stan/)、[Globoplay](../globoplay/)、[Twitch](../twitch/)、[SOOP（原 AfreecaTV）](../soop/)、[CHZZK（치지직）](../chzzk/)、[PandaTV（韩国）](../pandatv/)、[PandaTV（日本）](../pandatv-jp/)、[Kick](../kick/)、[17LIVE](../17live/)、[BIGO LIVE](../bigo-live/)、[TwitCasting](../twitcasting/)、[SHOWROOM](../showroom/) |
| ASN | AS2906、AS40027、AS55095 |
| 源文件 | [`data/services/streaming-intl.txt`](../../../data/services/streaming-intl.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 177 |
| DOMAIN-SUFFIX | 419 |
| DOMAIN-KEYWORD | 8 |
| IP-CIDR | 16 |
| IP-CIDR6 | 7 |
| PROCESS-NAME | 35 |
| **合计** | **662** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [streaming-intl.yaml](./streaming-intl.yaml) | classical | 662 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/streaming-intl/streaming-intl.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/streaming-intl/streaming-intl.yaml) |
| [streaming-intl_domain.txt](./streaming-intl_domain.txt) | domain | 596 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/streaming-intl/streaming-intl_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/streaming-intl/streaming-intl_domain.txt) |
| [streaming-intl_ipcidr.txt](./streaming-intl_ipcidr.txt) | ipcidr | 23 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/streaming-intl/streaming-intl_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/streaming-intl/streaming-intl_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  streaming-intl:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/streaming-intl/streaming-intl.yaml
    path: ./rules/streaming-intl.yaml
    interval: 86400

rules:
  - RULE-SET,streaming-intl,Global Streaming
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  streaming-intl-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/streaming-intl/streaming-intl_domain.txt
    path: ./rules/streaming-intl_domain.txt
    interval: 86400
  streaming-intl-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/streaming-intl/streaming-intl_ipcidr.txt
    path: ./rules/streaming-intl_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,streaming-intl-domain,Global Streaming
  - RULE-SET,streaming-intl-ipcidr,Global Streaming,no-resolve
```

- 示例里的 `Global Streaming` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 本规则包含上表「包含」里所有规则的全部内容，所有产品走同一策略时不用再添加它们；想让某个产品走别的策略，把它的细分规则写在本规则之前。

## 注意事项

- 适合让所有海外流媒体走同一个节点。不少服务**只允许特定地区观看**（如 BBC iPlayer 限英国、ABEMA 限日本、myTV SUPER 限香港、动画疯限台湾），需要不同地区的服务请把它们的单独规则写在本合集**前面**，各自指向对应地区的节点。
- 不含音乐（Spotify、Apple Music 等，见音乐分类）和抖音、TikTok（见社交分类）。YouTube、Apple TV 也分别包含在 Google、Apple 合集里，会跟着写在前面的合集走：通常把本合集写在 Google、Apple 后面；想让它们走本合集的策略，把 [YouTube](../youtube/)、[Apple TV](../apple-tv/) 单独写在最前面，或把本合集写在 Google、Apple 前面。
- 部分服务和新闻规则共用域名（如 FOX、Now TV、9Now），同时使用新闻规则时把本合集写在新闻规则前面。

## 数据来源

- 本仓库各流媒体、直播规则的合集；交叉核对 [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/GlobalMedia)（`GlobalMedia`）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/ProxyMedia.list)（`ProxyMedia`），用来发现还没有单独规则的服务
