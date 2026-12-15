<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 爱奇艺国际版（iQIYI）

爱奇艺面向海外的 iQIYI（iq.com）：网页、App 接口、会员订阅与海外视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.iq.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/iqiyi-intl.txt`](../../../data/services/iqiyi-intl.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 1 |
| **合计** | **8** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [iqiyi-intl.yaml](./iqiyi-intl.yaml) | classical | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/iqiyi-intl/iqiyi-intl.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/iqiyi-intl/iqiyi-intl.yaml) |
| [iqiyi-intl_domain.txt](./iqiyi-intl_domain.txt) | domain | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/iqiyi-intl/iqiyi-intl_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/iqiyi-intl/iqiyi-intl_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  iqiyi-intl:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/iqiyi-intl/iqiyi-intl.yaml
    path: ./rules/iqiyi-intl.yaml
    interval: 86400

rules:
  - RULE-SET,iqiyi-intl,爱奇艺国际版（iQIYI）
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  iqiyi-intl-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/iqiyi-intl/iqiyi-intl_domain.txt
    path: ./rules/iqiyi-intl_domain.txt
    interval: 86400

rules:
  - RULE-SET,iqiyi-intl-domain,爱奇艺国际版（iQIYI）
```

- 示例里的 `爱奇艺国际版（iQIYI）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向你要看的地区的节点**：iQIYI 国际版在东南亚、港澳台等地区运营，按 IP 判断地区，片库各不相同，中国大陆不能使用。
- 国际版的部分接口在 `iqiyi.com` 下（`intl.iqiyi.com`、`inter.iqiyi.com` 等），同时使用[爱奇艺](../iqiyi/)规则时把本规则写在它前面。两者共用的 `cache.video.iqiyi.com` 留在爱奇艺规则里。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/iQIYIIntl)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`iQiYi Global`；不收 Akamai 等共用 IP）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（iQIYI 地区检测）、[yt-dlp 的爱奇艺提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/iqiyi.py)（iq.com 接口）
- 官方网页版：[www.iq.com/](https://www.iq.com/)
