<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 翻墙与隐私工具

翻墙与隐私工具的官网、文档和下载：Tor、Lantern、Psiphon、自由门 / 无界浏览、VPN Gate、Outline、WireGuard、OpenVPN、V2Ray / sing-box / Clash 系客户端、GreatFire、OONI、EFF，各家 VPN 与代理服务商的官网，以及 IPFS 网关等

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://www.torproject.org |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/anticensorship.txt`](../../../data/services/anticensorship.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 167 |
| **合计** | **168** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [anticensorship.list](./anticensorship.list) | RULE-SET | 168 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/anticensorship/anticensorship.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/anticensorship/anticensorship.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/anticensorship/anticensorship.list,Anti-Censorship
```

- 示例里的 `Anti-Censorship` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 包括各家 VPN 与代理服务商的官网（v2fly `category-vpnservices`），不含订阅地址。
- 托管在 GitHub Pages 上的项目文档在 [GitHub](../github/) 规则里。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-anticensorship)（`category-anticensorship`、[`category-vpnservices`](https://github.com/v2fly/domain-list-community/blob/master/data/category-vpnservices)）
- [gfwlist](https://github.com/gfwlist/gfwlist)（自由门、无界浏览、UltraSurf 的域名，人工核对）
