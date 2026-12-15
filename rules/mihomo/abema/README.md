<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# ABEMA

CyberAgent 与朝日电视台的网络电视 ABEMA（原 AbemaTV）：网页、App 接口、直播与点播视频 CDN、DRM 授权

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://abema.tv |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/abema.txt`](../../../data/services/abema.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 7 |
| DOMAIN-SUFFIX | 8 |
| PROCESS-NAME | 1 |
| **合计** | **16** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [abema.yaml](./abema.yaml) | classical | 16 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/abema/abema.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/abema/abema.yaml) |
| [abema_domain.txt](./abema_domain.txt) | domain | 15 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/abema/abema_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/abema/abema_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  abema:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/abema/abema.yaml
    path: ./rules/abema.yaml
    interval: 86400

rules:
  - RULE-SET,abema,ABEMA
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  abema-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/abema/abema_domain.txt
    path: ./rules/abema_domain.txt
    interval: 86400

rules:
  - RULE-SET,abema-domain,ABEMA
```

- 示例里的 `ABEMA` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **ABEMA 只允许日本 IP 观看，请把本规则指向日本节点。**
- 不收同属 CyberAgent、但没有地区限制的其他服务（Ameba 博客 `ameba.jp`、`ameblo.jp`、Ameba Ownd、WINTICKET 等）。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/abema)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/AbemaTV)（只取 ABEMA 部分）
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/AbemaTV.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`AbemaTV`）
- 社区工具：[yt-dlp 的 ABEMA 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/abematv.py)、[streamlink 的 ABEMA 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/abematv.py)、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（ABEMA 地区检测）
- 官方网页版：[abema.tv/](https://abema.tv/)
