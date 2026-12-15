<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Paramount+

Paramount+（原 CBS All Access）网页、App 接口、视频 CDN 与播放授权

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.paramountplus.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/paramount-plus.txt`](../../../data/services/paramount-plus.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 1 |
| **合计** | **9** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [paramount-plus.yaml](./paramount-plus.yaml) | classical | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paramount-plus/paramount-plus.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/paramount-plus/paramount-plus.yaml) |
| [paramount-plus_domain.txt](./paramount-plus_domain.txt) | domain | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paramount-plus/paramount-plus_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/paramount-plus/paramount-plus_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  paramount-plus:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paramount-plus/paramount-plus.yaml
    path: ./rules/paramount-plus.yaml
    interval: 86400

rules:
  - RULE-SET,paramount-plus,Paramount+
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  paramount-plus-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/paramount-plus/paramount-plus_domain.txt
    path: ./rules/paramount-plus_domain.txt
    interval: 86400

rules:
  - RULE-SET,paramount-plus-domain,Paramount+
```

- 示例里的 `Paramount+` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向你订阅 Paramount+ 的地区的节点**：Paramount+ 按 IP 判断地区，美国、英国、加拿大、澳大利亚、拉美及部分欧洲国家可用，片库各不相同；中国大陆不提供服务。
- `cbsi.com`、`cbsivideo.com` 是 CBS 的视频平台，也在[国际外文媒体](../news-intl/)规则里（CBS 新闻的视频同样用它）；两者指向不同节点时把本规则写在前面。
- 不收 Comcast 的共用视频平台 `link.theplatform.com`。Pluto TV 同属派拉蒙，见 [Pluto TV](../pluto-tv/) 规则。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/ParamountPlus)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Paramount+`）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`paramountplus`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Paramount+ 地区检测）、[yt-dlp 的 CBS 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/cbs.py)
- 官方网页版：[www.paramountplus.com/](https://www.paramountplus.com/)
