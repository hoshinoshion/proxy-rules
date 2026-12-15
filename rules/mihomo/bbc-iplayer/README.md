<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# BBC iPlayer

BBC iPlayer（含 BBC Sounds）的地区检测与播放接口、英国视频与音频流 CDN，以及电视牌照网站

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.bbc.co.uk/iplayer |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/bbc-iplayer.txt`](../../../data/services/bbc-iplayer.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 17 |
| DOMAIN-SUFFIX | 3 |
| DOMAIN-KEYWORD | 1 |
| PROCESS-NAME | 1 |
| **合计** | **22** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [bbc-iplayer.yaml](./bbc-iplayer.yaml) | classical | 22 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bbc-iplayer/bbc-iplayer.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bbc-iplayer/bbc-iplayer.yaml) |
| [bbc-iplayer_domain.txt](./bbc-iplayer_domain.txt) | domain | 20 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bbc-iplayer/bbc-iplayer_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bbc-iplayer/bbc-iplayer_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  bbc-iplayer:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bbc-iplayer/bbc-iplayer.yaml
    path: ./rules/bbc-iplayer.yaml
    interval: 86400

rules:
  - RULE-SET,bbc-iplayer,BBC iPlayer
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  bbc-iplayer-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bbc-iplayer/bbc-iplayer_domain.txt
    path: ./rules/bbc-iplayer_domain.txt
    interval: 86400

rules:
  - RULE-SET,bbc-iplayer-domain,BBC iPlayer
```

- 示例里的 `BBC iPlayer` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **BBC iPlayer 只允许英国 IP 观看，请把本规则指向英国节点**；BBC Sounds 的部分节目同样只限英国。
- iPlayer 的网页和 BBC 新闻同在 `bbc.co.uk` 下，按域名无法分开，留在[国际外文媒体](../news-intl/)规则里。本规则只收决定能否播放的部分：地区检测与播放地址接口 `open.live.bbc.co.uk`、名字带 `uk-live` 的 Akamai 视频流主机、`bbcfmt` 系列 CDN 主机（含关键词 `bbcfmt`，使用 mihomo domain 规则集时这部分会缺失），请写在国际外文媒体规则**前面**。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/BBC)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/BBCiPlayer.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`BBC`；只取 iPlayer 部分，新闻网站在国际外文媒体规则里）
- 社区工具：[streamlink 的 BBC iPlayer 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/bbciplayer.py)、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（BBC iPlayer 地区检测）
