<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 有线 Fantv

香港有线电视（i-CABLE）旗下的免费网上平台 Fantv：网页与 App 的直播、点播

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.fantv.hk |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/fantv.txt`](../../../data/services/fantv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [fantv.yaml](./fantv.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/fantv/fantv.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/fantv/fantv.yaml) |
| [fantv_domain.txt](./fantv_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/fantv/fantv_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/fantv/fantv_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  fantv:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/fantv/fantv.yaml
    path: ./rules/fantv.yaml
    interval: 86400

rules:
  - RULE-SET,fantv,有线 Fantv
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  fantv-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/fantv/fantv_domain.txt
    path: ./rules/fantv_domain.txt
    interval: 86400

rules:
  - RULE-SET,fantv-domain,有线 Fantv
```

- 示例里的 `有线 Fantv` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **Fantv 部分直播和节目只允许香港 IP 观看，请把本规则指向香港节点。**
- 有线新闻和有线电视官网（`i-cable.com`、`cabletv.com.hk`）在[国际中文媒体](../news-intl-zh/)规则里。目前没有专门的规则仓库收录 Fantv；`www.fantv.hk` 对审计脚本经常超时，补漏主要靠 i-CABLE 官网和请求日志。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/cabletv)（只取 Fantv 部分）
- 官方网页版：[www.i-cable.com/](https://www.i-cable.com/)、[www.fantv.hk/](https://www.fantv.hk/)（并顺着页面链接读帮助、支持设备等子页面）
