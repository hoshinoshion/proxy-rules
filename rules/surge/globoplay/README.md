<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Globoplay

巴西环球集团（Grupo Globo）的流媒体 Globoplay：网页、App 接口、播放与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://globoplay.globo.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/globoplay.txt`](../../../data/services/globoplay.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 4 |
| PROCESS-NAME | 1 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [globoplay.list](./globoplay.list) | RULE-SET | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/globoplay/globoplay.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/globoplay/globoplay.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/globoplay/globoplay.list,Globoplay
```

- 示例里的 `Globoplay` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **Globoplay 主要面向巴西，请把本规则指向巴西节点**；巴西以外的用户使用 Globoplay 国际版，片库不同。
- 只收 Globoplay 专用的主机。`globo.com` 整个域名（G1 新闻、GE 体育、Globo 账号登录等）在[国际外文媒体](../news-intl/)规则里，同时使用时把本规则写在前面；登录因为地区出错时，把国际外文媒体规则也指向巴西节点。

## 数据来源

- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`globoplay`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/globo)（只取 Globoplay 部分）
- 社区工具：[yt-dlp 的 Globo 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/globo.py)（播放接口 `playback.video.globo.com`）
- 官方网页版：[globoplay.globo.com/](https://globoplay.globo.com/)
