<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# IP 查询与检测（国外）

国外的 IP 查询、IP 归属地与质量检测、DNS / WebRTC 泄露检测、IPv6 连通性测试网站与接口：ipinfo、ip.sb、ping0、Scamalytics、IPQualityScore、whoer、ipleak、test-ipv6 等

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://ipinfo.io |
| 探索时间 | 2026-12-14 |
| 建议策略 | `自建` |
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
  - RULE-SET,ip-check,自建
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
  - RULE-SET,ip-check-domain,自建
```


## 注意事项

- **为什么单独做**：部分机场会屏蔽 IP 查询网站（DuyaoSS 整理的审计规则里有屏蔽 whatismyip、ipip 等的），用来检查节点的 IP 归属、风险评分时会打不开。走自建代理时查到的是自建服务器的 IP；想查某个机场节点，临时把本规则指到那个节点即可。示例里的策略组 `自建` 换成你自己指向自建服务器的策略组。
- 收录量较大（约 1600 个域名，绝大多数是各国小型 IP 查询站），整份照收 v2fly 的分类列表；规则只含域名，不影响匹配性能。
- 浏览器指纹检测站（BrowserLeaks 等）同时属于隐私工具，收在本规则里，[翻墙与隐私工具](../anticensorship/) 不重复收录。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-ip-geo-detect)（`category-ip-geo-detect` 中不带 `@cn` 的条目，含 `test-ipv6`）
- 机场屏蔽依据：[DuyaoSS：部分机场的 TOS 或审计规则](https://www.duyaoss.com/archives/2706/)
