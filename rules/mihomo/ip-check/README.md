<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# IP 查询与检测（海外）

海外的 IP 查询、IP 归属地与质量检测、DNS / WebRTC 泄露检测、IPv6 连通性测试网站与接口：ipinfo、ip.sb、ping0、Scamalytics、IPQualityScore、whoer、ipleak、test-ipv6 等

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://ipinfo.io |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/ip-check.txt`](../../../data/services/ip-check.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 109 |
| DOMAIN-SUFFIX | 1523 |
| **合计** | **1632** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [ip-check.yaml](./ip-check.yaml) | classical | 1632 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ip-check/ip-check.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ip-check/ip-check.yaml) |
| [ip-check_domain.txt](./ip-check_domain.txt) | domain | 1632 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ip-check/ip-check_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ip-check/ip-check_domain.txt) |
| [ip-check_domain.mrs](./ip-check_domain.mrs) | domain（mrs） | 1632 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ip-check/ip-check_domain.mrs) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ip-check/ip-check_domain.mrs) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  ip-check:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ip-check/ip-check.yaml
    path: ./rules/ip-check.yaml
    interval: 86400

rules:
  - RULE-SET,ip-check,IP 查询与检测（海外）
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  ip-check-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ip-check/ip-check_domain.txt
    path: ./rules/ip-check_domain.txt
    interval: 86400

rules:
  - RULE-SET,ip-check-domain,IP 查询与检测（海外）
```

也可以用 mrs 二进制格式（内容与 txt 相同，体积更小、加载更快）：把 `format` 改成 `mrs`，链接和路径里的 `.txt` 换成 `.mrs`。

- 示例里的 `IP 查询与检测（海外）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 浏览器指纹检测站（BrowserLeaks 等）也在本规则里。
- `check.torproject.org` 也被 [翻墙与隐私工具](../anticensorship/) 的 `torproject.org` 覆盖，两者指向不同节点时，把本规则写在它前面。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-ip-geo-detect)（`category-ip-geo-detect` 中不带 `@cn` 的条目，含 `test-ipv6`）
