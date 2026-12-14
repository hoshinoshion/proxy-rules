<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# IP 查询与检测（国内）

国内的 IP 查询与检测网站：IPIP.NET、ip.cn、ip138、ipw.cn、纯真 cz88、站长工具等

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://www.ipip.net |
| 探索时间 | 2026-12-14 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/ip-check-cn.txt`](../../../data/services/ip-check-cn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 10 |
| DOMAIN-SUFFIX | 44 |
| **合计** | **54** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [ip-check-cn.yaml](./ip-check-cn.yaml) | classical | 54 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ip-check-cn/ip-check-cn.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ip-check-cn/ip-check-cn.yaml) |
| [ip-check-cn_domain.txt](./ip-check-cn_domain.txt) | domain | 54 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ip-check-cn/ip-check-cn_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ip-check-cn/ip-check-cn_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  ip-check-cn:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ip-check-cn/ip-check-cn.yaml
    path: ./rules/ip-check-cn.yaml
    interval: 86400

rules:
  - RULE-SET,ip-check-cn,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  ip-check-cn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ip-check-cn/ip-check-cn_domain.txt
    path: ./rules/ip-check-cn_domain.txt
    interval: 86400

rules:
  - RULE-SET,ip-check-cn-domain,DIRECT
```


## 注意事项

- **建议直连**：国内 IP 查询网站用来查本地宽带的 IP 与归属地，直连才能查到真实结果；配合 [IP 查询与检测（国外）](../ip-check/) 可以同时看到国内直连与代理出口两个 IP（很多分流检测页面就是这么做的）。
- IPIP.NET（`ipip.net`）在 v2fly 里没有标 `@cn`，但它是国内公司、服务器在国内，收在本规则。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-ip-geo-detect)（`category-ip-geo-detect` 中带 `@cn` 的条目，含 `ipip`、`test-ipv6`）
