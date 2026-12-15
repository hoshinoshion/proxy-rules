<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Twitch

亚马逊旗下的直播平台 Twitch：网页、App 接口、聊天、直播与录像视频流、扩展

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://www.twitch.tv |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/twitch.txt`](../../../data/services/twitch.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 27 |
| DOMAIN-SUFFIX | 8 |
| PROCESS-NAME | 1 |
| **合计** | **36** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [twitch.yaml](./twitch.yaml) | classical | 36 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/twitch/twitch.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/twitch/twitch.yaml) |
| [twitch_domain.txt](./twitch_domain.txt) | domain | 35 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/twitch/twitch_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/twitch/twitch_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  twitch:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/twitch/twitch.yaml
    path: ./rules/twitch.yaml
    interval: 86400

rules:
  - RULE-SET,twitch,Twitch
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  twitch-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/twitch/twitch_domain.txt
    path: ./rules/twitch_domain.txt
    interval: 86400

rules:
  - RULE-SET,twitch-domain,Twitch
```

- 示例里的 `Twitch` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- Twitch 在中国大陆无法访问，**需要代理**；直播本身没有地区限制，选延迟低的节点即可。
- 直播流的播放列表和视频分片在 `ttvnw.net` 和 `live-video.net` 下。`live-video.net` 是亚马逊 Amazon IVS（由 Twitch 的直播技术衍生）的域名，Kick 等其他直播平台也在用，与它们指向不同节点时注意规则顺序。
- 没有 IP 规则：Twitch 的 AS46489 目前不宣告任何 IP 段，服务托管在亚马逊 AWS 上。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/twitch)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Twitch)（不收其中的 AWS IP 段和第三方扩展主机）
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Twitch.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Twitch`）、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`twitch`）
- 社区工具：[yt-dlp 的 Twitch 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/twitch.py)、[streamlink 的 Twitch 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/twitch.py)
- ASN：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS46489 无宣告前缀）
- 官方网页版：[www.twitch.tv/](https://www.twitch.tv/)
