<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# U-NEXT

日本流媒体 U-NEXT（2023 年合并 Paravi）：网页、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://video.unext.jp |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/u-next.txt`](../../../data/services/u-next.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 4 |
| PROCESS-NAME | 1 |
| **合计** | **7** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [u-next.yaml](./u-next.yaml) | classical | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/u-next/u-next.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/u-next/u-next.yaml) |
| [u-next_domain.txt](./u-next_domain.txt) | domain | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/u-next/u-next_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/u-next/u-next_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  u-next:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/u-next/u-next.yaml
    path: ./rules/u-next.yaml
    interval: 86400

rules:
  - RULE-SET,u-next,U-NEXT
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  u-next-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/u-next/u-next_domain.txt
    path: ./rules/u-next_domain.txt
    interval: 86400

rules:
  - RULE-SET,u-next-domain,U-NEXT
```

- 示例里的 `U-NEXT` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **U-NEXT 只允许日本 IP 观看，请把本规则指向日本节点。**

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/unext)
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（U-NEXT 地区检测）
- 官方网页版：[video.unext.jp/](https://video.unext.jp/)、[help.unext.jp/](https://help.unext.jp/)（并顺着页面链接读帮助、支持设备等子页面）
