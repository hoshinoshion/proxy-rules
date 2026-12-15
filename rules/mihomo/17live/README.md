<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 17LIVE

直播平台 17LIVE（一起直播，原 17 Media）：网页、App 接口与直播流

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://17.live |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/17live.txt`](../../../data/services/17live.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| PROCESS-NAME | 1 |
| **合计** | **3** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [17live.yaml](./17live.yaml) | classical | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/17live/17live.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/17live/17live.yaml) |
| [17live_domain.txt](./17live_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/17live/17live_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/17live/17live_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  17live:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/17live/17live.yaml
    path: ./rules/17live.yaml
    interval: 86400

rules:
  - RULE-SET,17live,17LIVE
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  17live-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/17live/17live_domain.txt
    path: ./rules/17live_domain.txt
    interval: 86400

rules:
  - RULE-SET,17live-domain,17LIVE
```

- 示例里的 `17LIVE` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- 17LIVE 主要在台湾、日本、香港等地运营，**一般选延迟低的节点即可**；各地区的主播和活动按账号地区区分。

## 数据来源

- 社区工具：[yt-dlp 的 17LIVE 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/ichinanalive.py)、[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/17live.py)（17LIVE 直播源）
- 官方网页版：[17.live/](https://17.live/)
