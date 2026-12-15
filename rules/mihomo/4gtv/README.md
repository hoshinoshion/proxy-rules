<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 四季线上 4gTV

台湾流媒体四季线上 4gTV：网页、App 接口、电视直播与点播

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.4gtv.tv |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/4gtv.txt`](../../../data/services/4gtv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [4gtv.yaml](./4gtv.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/4gtv/4gtv.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/4gtv/4gtv.yaml) |
| [4gtv_domain.txt](./4gtv_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/4gtv/4gtv_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/4gtv/4gtv_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  4gtv:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/4gtv/4gtv.yaml
    path: ./rules/4gtv.yaml
    interval: 86400

rules:
  - RULE-SET,4gtv,四季线上 4gTV
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  4gtv-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/4gtv/4gtv_domain.txt
    path: ./rules/4gtv_domain.txt
    interval: 86400

rules:
  - RULE-SET,4gtv-domain,四季线上 4gTV
```

- 示例里的 `四季线上 4gTV` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **4gTV 只允许台湾 IP 观看，请把本规则指向台湾节点。**
- 视频 CDN 只收 4gTV 专用的中华电信 HiNet CDN 主机，不收 `hinet.net` 整个域名。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/ftv)（只取 `4gtv.tv`，民视新闻在国际中文媒体规则里）、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`4gtv`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（4gTV 地区检测）
- 官方网页版：[www.4gtv.tv/](https://www.4gtv.tv/)
