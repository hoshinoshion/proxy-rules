<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 蒸汽平台

蒸汽平台（Steam 中国版，完美世界运营）与完美世界运营的 CS2、Dota 2 国服：官网、商店、客户端与下载

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://store.steamchina.com |
| 探索时间 | 2026-12-11 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/steam-china.txt`](../../../data/services/steam-china.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 4 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [steam-china.yaml](./steam-china.yaml) | classical | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam-china/steam-china.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/steam-china/steam-china.yaml) |
| [steam-china_domain.txt](./steam-china_domain.txt) | domain | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam-china/steam-china_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/steam-china/steam-china_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  steam-china:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam-china/steam-china.yaml
    path: ./rules/steam-china.yaml
    interval: 86400

rules:
  - RULE-SET,steam-china,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  steam-china-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam-china/steam-china_domain.txt
    path: ./rules/steam-china_domain.txt
    interval: 86400

rules:
  - RULE-SET,steam-china-domain,DIRECT
```


## 注意事项

- **必须直连**：服务器都在中国大陆，走代理反而慢，国服还可能因为境外 IP 登录受限。
- 和 [Steam](../steam/) 规则没有重叠，写在哪里都可以。国内下载节点 `content.steamchina.com` 同时在 [Steam 游戏下载](../steam-download/) 规则里（国际版 Steam 选国内下载地区时也会用到），两条规则都是直连，不冲突。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/steam)（带 `@cn` 的「完美」「蒸汽中国」部分）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/SteamCN)（`SteamCN`）
- 国内节点：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/accelerated-domains.china.conf)
- 官方网页版：[store.steamchina.com](https://store.steamchina.com/)
