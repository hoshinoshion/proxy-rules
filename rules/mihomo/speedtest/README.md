<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 测速（海外）

海外测速网站与测速服务器：Ookla Speedtest（含各地测速节点）、Cloudflare 测速、nPerf、LibreSpeed、M-Lab、Hetzner 等主机商测速点，以及各国运营商、监管机构的测速网站

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://www.speedtest.net |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/speedtest.txt`](../../../data/services/speedtest.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 303 |
| DOMAIN-KEYWORD | 1 |
| **合计** | **306** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [speedtest.yaml](./speedtest.yaml) | classical | 306 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest/speedtest.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/speedtest/speedtest.yaml) |
| [speedtest_domain.txt](./speedtest_domain.txt) | domain | 305 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest/speedtest_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/speedtest/speedtest_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  speedtest:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest/speedtest.yaml
    path: ./rules/speedtest.yaml
    interval: 86400

rules:
  - RULE-SET,speedtest,Speedtest
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉关键词规则）：

```yaml
rule-providers:
  speedtest-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest/speedtest_domain.txt
    path: ./rules/speedtest_domain.txt
    interval: 86400

rules:
  - RULE-SET,speedtest-domain,Speedtest
```

- 示例里的 `Speedtest` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 要写在 [测速（国内）](../speedtest-cn/) 之后：本规则含关键词 `speedtest`（匹配 Ookla 各地的测速节点），也会匹配到国内的 `speedtest.cn`。
- `fast.com` 在 [Netflix](../netflix/) 规则里，`speed.googlefiber.net` 在 [Google](../google/) 规则里。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-speedtest)（`category-speedtest` 中不带 `@cn` 的条目，含 `ookla-speedtest`、`openspeedtest`）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Speedtest)（`Speedtest`，含关键词 `speedtest`）
