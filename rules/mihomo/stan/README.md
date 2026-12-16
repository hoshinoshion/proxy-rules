<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Stan

澳大利亚 Nine 旗下的付费流媒体 Stan：网页、App 接口与视频

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.stan.com.au |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/stan.txt`](../../../data/services/stan.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [stan.yaml](./stan.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/stan/stan.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/stan/stan.yaml) |
| [stan_domain.txt](./stan_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/stan/stan_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/stan/stan_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  stan:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/stan/stan.yaml
    path: ./rules/stan.yaml
    interval: 86400

rules:
  - RULE-SET,stan,Stan
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  stan-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/stan/stan_domain.txt
    path: ./rules/stan_domain.txt
    interval: 86400

rules:
  - RULE-SET,stan-domain,Stan
```

- 示例里的 `Stan` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **Stan 只允许澳大利亚 IP 观看，请把本规则指向澳大利亚节点。**

## 数据来源

- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Stan 地区检测用的 `api.stan.com.au`）
- 流量识别库：[Netify：Stan Video](https://www.netify.ai/resources/applications/stan-video)（人工核对，列出自有域名 `stan.com.au`、`stan.video`）
- 官方网页版：[www.stan.com.au/](https://www.stan.com.au/)、[帮助中心](https://help.stan.com.au/)、[网页播放器](https://play.stan.com.au/)
