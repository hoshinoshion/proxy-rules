<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# SHOWROOM

日本直播平台 SHOWROOM：网页、App 接口与直播流

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://www.showroom-live.com |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/showroom.txt`](../../../data/services/showroom.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| PROCESS-NAME | 1 |
| **合计** | **3** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [showroom.yaml](./showroom.yaml) | classical | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/showroom/showroom.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/showroom/showroom.yaml) |
| [showroom_domain.txt](./showroom_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/showroom/showroom_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/showroom/showroom_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  showroom:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/showroom/showroom.yaml
    path: ./rules/showroom.yaml
    interval: 86400

rules:
  - RULE-SET,showroom,SHOWROOM
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  showroom-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/showroom/showroom_domain.txt
    path: ./rules/showroom_domain.txt
    interval: 86400

rules:
  - RULE-SET,showroom-domain,SHOWROOM
```

- 示例里的 `SHOWROOM` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- SHOWROOM 海外也能观看，**一般选延迟低的节点即可**（日本节点最稳）。
- 目前没有专门的规则仓库收录 SHOWROOM。2026-12-16 补查了官网各页面和网页版脚本，没有发现 `showroom-live.com` 以外的自有域名。

## 数据来源

- 社区工具：[yt-dlp 的 SHOWROOM 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/showroomlive.py)、[streamlink 的 SHOWROOM 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/showroom.py)
- 官方网页版：[www.showroom-live.com/](https://www.showroom-live.com/)、[www.showroom-live.com/onlive](https://www.showroom-live.com/onlive)（并顺着页面链接读帮助、支持设备等子页面）
