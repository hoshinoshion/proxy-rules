<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 测速（国内）

国内测速网站与测速服务器：测速网 speedtest.cn、各高校测速站（中科大、南大、上大等），以及 17CE、ITDOG、BOCE 这类国内多节点网络测试工具

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://www.speedtest.cn |
| 探索时间 | 2026-12-16 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/speedtest-cn.txt`](../../../data/services/speedtest-cn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 26 |
| DOMAIN-SUFFIX | 21 |
| **合计** | **47** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [speedtest-cn.yaml](./speedtest-cn.yaml) | classical | 47 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest-cn/speedtest-cn.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/speedtest-cn/speedtest-cn.yaml) |
| [speedtest-cn_domain.txt](./speedtest-cn_domain.txt) | domain | 47 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest-cn/speedtest-cn_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/speedtest-cn/speedtest-cn_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  speedtest-cn:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest-cn/speedtest-cn.yaml
    path: ./rules/speedtest-cn.yaml
    interval: 86400

rules:
  - RULE-SET,speedtest-cn,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  speedtest-cn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest-cn/speedtest-cn_domain.txt
    path: ./rules/speedtest-cn_domain.txt
    interval: 86400

rules:
  - RULE-SET,speedtest-cn-domain,DIRECT
```


## 注意事项

- 建议直连。要写在 [测速（海外）](../speedtest/) 之前。
- 也收录了测速网和 Speedtest（Ookla）在国内的运营商测速节点，节点列表每周随审计更新。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-speedtest)（`category-speedtest` 中带 `@cn` 的条目）
- 测速网节点：[spiritLHLS/speedtest.cn-CN-ID](https://github.com/spiritLHLS/speedtest.cn-CN-ID)（每日更新的国内测速节点列表，含运营商测速服务器在 Ookla 上的地址）
- 国内多节点网络测试工具（17CE、ITDOG、BOCE）：人工整理
