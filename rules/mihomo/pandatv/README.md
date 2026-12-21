<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# PandaTV（韩国）

韩国直播平台 PandaTV（팬더티비，PandaLive）韩国站：网页、App 接口与静态资源，以及与日本站共用的 CDN、接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://www.pandalive.co.kr |
| 探索时间 | 2026-12-17 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/pandatv.txt`](../../../data/services/pandatv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 2 |
| **合计** | **3** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [pandatv.yaml](./pandatv.yaml) | classical | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pandatv/pandatv.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pandatv/pandatv.yaml) |
| [pandatv_domain.txt](./pandatv_domain.txt) | domain | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pandatv/pandatv_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pandatv/pandatv_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  pandatv:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pandatv/pandatv.yaml
    path: ./rules/pandatv.yaml
    interval: 86400

rules:
  - RULE-SET,pandatv,PandaTV（韩国）
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  pandatv-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pandatv/pandatv_domain.txt
    path: ./rules/pandatv_domain.txt
    interval: 86400

rules:
  - RULE-SET,pandatv-domain,PandaTV（韩国）
```

- 示例里的 `PandaTV（韩国）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- PandaTV 面向韩国用户，**建议指向韩国节点**，延迟最低；遇到地区限制时也要用韩国节点。
- 日本站（`pandalive.co.jp`）见「PandaTV（日本）」（`pandatv-jp`）。日本站也从本规则的 `cdn.pandalive.co.kr` 加载静态资源，共用的 CDN、接口只收在本规则里。
- 目前没有专门的规则仓库收录 PandaTV。网页版的接口、聊天和统计在 `bktv.kr` 下（2026-12-16 从网页版脚本中找到）。

## 数据来源

- 社区工具：[yt-dlp 的 PandaTV 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/pandatv.py)、[streamlink 的 PandaLive 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/pandalive.py)
- 官方网页版：[www.pandalive.co.kr/](https://www.pandalive.co.kr/)、[www.pandalive.co.kr/live](https://www.pandalive.co.kr/live)（并顺着页面链接读帮助、支持设备等子页面）
