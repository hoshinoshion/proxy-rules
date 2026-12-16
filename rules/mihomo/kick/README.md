<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Kick

直播平台 Kick：网页、App 接口、聊天与静态资源

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://kick.com |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/kick.txt`](../../../data/services/kick.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [kick.yaml](./kick.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/kick/kick.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/kick/kick.yaml) |
| [kick_domain.txt](./kick_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/kick/kick_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/kick/kick_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  kick:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/kick/kick.yaml
    path: ./rules/kick.yaml
    interval: 86400

rules:
  - RULE-SET,kick,Kick
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  kick-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/kick/kick_domain.txt
    path: ./rules/kick_domain.txt
    interval: 86400

rules:
  - RULE-SET,kick-domain,Kick
```

- 示例里的 `Kick` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- Kick 在中国大陆无法正常访问，**需要代理**；直播本身没有地区限制，选延迟低的节点即可。
- 直播视频流走亚马逊 Amazon IVS（`live-video.net`），这个域名收在 [Twitch](../twitch/) 规则里（Twitch 也用它），只用 Kick 时也要让它走代理。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/kick)
- 社区工具：[yt-dlp 的 Kick 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/kick.py)、[streamlink 的 Kick 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/kick.py)
- 官方网页版：[kick.com/](https://kick.com/)、[kick.com/browse](https://kick.com/browse)（并顺着页面链接读帮助、支持设备等子页面）
