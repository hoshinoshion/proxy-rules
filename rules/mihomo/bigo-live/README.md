<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# BIGO LIVE

新加坡 BIGO 旗下的直播平台 BIGO LIVE：网页、App 接口与直播流

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://www.bigo.tv |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/bigo-live.txt`](../../../data/services/bigo-live.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 4 |
| PROCESS-NAME | 1 |
| **合计** | **5** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [bigo-live.yaml](./bigo-live.yaml) | classical | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bigo-live/bigo-live.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bigo-live/bigo-live.yaml) |
| [bigo-live_domain.txt](./bigo-live_domain.txt) | domain | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bigo-live/bigo-live_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bigo-live/bigo-live_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  bigo-live:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bigo-live/bigo-live.yaml
    path: ./rules/bigo-live.yaml
    interval: 86400

rules:
  - RULE-SET,bigo-live,BIGO LIVE
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  bigo-live-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bigo-live/bigo-live_domain.txt
    path: ./rules/bigo-live_domain.txt
    interval: 86400

rules:
  - RULE-SET,bigo-live-domain,BIGO LIVE
```

- 示例里的 `BIGO LIVE` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- BIGO LIVE 在中国大陆不提供服务，**需要代理**，选延迟低的节点即可。

## 数据来源

- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`bigo_live`）
- 社区工具：[yt-dlp 的 BIGO 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/bigo.py)、[streamlink 的 BIGO 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/bigo.py)、[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/bigo.py)（BIGO 直播源）
- 官方网页版：[www.bigo.tv/](https://www.bigo.tv/)
