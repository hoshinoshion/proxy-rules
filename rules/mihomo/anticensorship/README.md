<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 翻墙与隐私工具

翻墙与隐私工具的官网、文档和下载：Tor、Lantern、Psiphon、自由门 / 无界浏览、VPN Gate、Outline、WireGuard、OpenVPN、V2Ray / sing-box / Clash 系客户端、GreatFire、OONI、EFF，各家 VPN 与机场的官网，以及 IPFS 网关等

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://www.torproject.org |
| 探索时间 | 2026-12-14 |
| 建议策略 | `自建` |
| 源文件 | [`data/services/anticensorship.txt`](../../../data/services/anticensorship.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 194 |
| **合计** | **195** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [anticensorship.yaml](./anticensorship.yaml) | classical | 195 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anticensorship/anticensorship.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/anticensorship/anticensorship.yaml) |
| [anticensorship_domain.txt](./anticensorship_domain.txt) | domain | 195 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anticensorship/anticensorship_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/anticensorship/anticensorship_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  anticensorship:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anticensorship/anticensorship.yaml
    path: ./rules/anticensorship.yaml
    interval: 86400

rules:
  - RULE-SET,anticensorship,自建
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  anticensorship-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anticensorship/anticensorship_domain.txt
    path: ./rules/anticensorship_domain.txt
    interval: 86400

rules:
  - RULE-SET,anticensorship-domain,自建
```


## 注意事项

- **为什么单独做**：这些网站在国内基本都被墙，常见的 V2bX 节点安装脚本默认屏蔽 `torproject`、自由门（`dongtaiwang`）、无界浏览（`wujieliulan`）等域名，机场节点经常打不开。示例里的策略组 `自建` 换成你自己指向自建服务器的策略组。
- 本规则也收了各家 VPN 与机场的官网（来自 v2fly `category-vpnservices`），机场节点全部失效时可以用自建代理打开机场官网续费、更新订阅。订阅更新本身用的是机场给的订阅地址，不在本规则里。
- 托管在 GitHub Pages 上的项目文档（如 `xtls.github.io`、`metacubex.github.io`）跟随 [GitHub](../github/) 规则，本规则不重复收录；浏览器指纹与泄露检测站（BrowserLeaks 等）在 [IP 查询与检测（国外）](../ip-check/) 里。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-anticensorship)（`category-anticensorship`、[`category-vpnservices`](https://github.com/v2fly/domain-list-community/blob/master/data/category-vpnservices)）
- [gfwlist](https://github.com/gfwlist/gfwlist)（自由门、无界浏览、UltraSurf 的域名，人工核对）
- 机场屏蔽依据：[V2bX-script（wyx2685）](https://github.com/wyx2685/V2bX-script/blob/master/initconfig.sh) 生成的默认路由屏蔽规则（`torproject`、`dongtaiwang`、`wujieliulan`）
