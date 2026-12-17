<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# SOOP（原 AfreecaTV）

韩国直播平台 SOOP（2024 年由 AfreecaTV 改名）：韩国站 sooplive.co.kr、海外站 SOOP Global（sooplive.com）的网页、App 接口、直播与录像视频流

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://www.sooplive.co.kr |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/soop.txt`](../../../data/services/soop.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 3 |
| PROCESS-NAME | 1 |
| **合计** | **5** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [soop.yaml](./soop.yaml) | classical | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/soop/soop.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/soop/soop.yaml) |
| [soop_domain.txt](./soop_domain.txt) | domain | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/soop/soop_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/soop/soop_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  soop:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/soop/soop.yaml
    path: ./rules/soop.yaml
    interval: 86400

rules:
  - RULE-SET,soop,SOOP（原 AfreecaTV）
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  soop-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/soop/soop_domain.txt
    path: ./rules/soop_domain.txt
    interval: 86400

rules:
  - RULE-SET,soop-domain,SOOP（原 AfreecaTV）
```

- 示例里的 `SOOP（原 AfreecaTV）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向韩国节点**：SOOP 韩国站的主播可以设置「禁止海外观看」，这类直播只能用韩国 IP 看。只看海外站 SOOP Global 的话，选延迟低的节点即可。
- 旧域名 `afreecatv.com` 仍有部分接口和录像在用，一并收录。

## 数据来源

- 社区工具：[yt-dlp 的 SOOP 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/afreecatv.py)、[streamlink 的 SOOP 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/soop.py)、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（AfreecaTV 地区检测）
- 官方网页版：[www.sooplive.co.kr/](https://www.sooplive.co.kr/)、[www.sooplive.com/](https://www.sooplive.com/)
