<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# niconico

DWANGO 旗下的 niconico：niconico 动画、niconico 生放送、niconico 频道、静画与漫画、大百科的网页、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.nicovideo.jp |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/niconico.txt`](../../../data/services/niconico.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 10 |
| PROCESS-NAME | 1 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [niconico.yaml](./niconico.yaml) | classical | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/niconico/niconico.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/niconico/niconico.yaml) |
| [niconico_domain.txt](./niconico_domain.txt) | domain | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/niconico/niconico_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/niconico/niconico_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  niconico:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/niconico/niconico.yaml
    path: ./rules/niconico.yaml
    interval: 86400

rules:
  - RULE-SET,niconico,niconico
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  niconico-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/niconico/niconico_domain.txt
    path: ./rules/niconico_domain.txt
    interval: 86400

rules:
  - RULE-SET,niconico-domain,niconico
```

- 示例里的 `niconico` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **看情况指向日本节点**：niconico 大部分内容海外也能看，但部分动画、频道节目和生放送只允许日本 IP，需要时把本规则指向日本节点。
- `nico` 是 DWANGO 自有的顶级域名（如视频分发 `dmc.nico`、`*.domand.nicovideo.jp`），整个收录。不收 `socdm.com`（第三方广告平台）。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/niconico)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Niconico)
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Niconico.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`niconico`）
- 社区工具：[yt-dlp 的 niconico 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/niconico.py)、[streamlink 的 niconico 生放送插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/nicolive.py)
- 官方网页版：[www.nicovideo.jp/](https://www.nicovideo.jp/)
