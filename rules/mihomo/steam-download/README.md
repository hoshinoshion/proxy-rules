<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Steam 游戏下载

Steam 游戏与更新下载（SteamPipe 内容服务器，含阿里云、腾讯云、白山云、金山云等国内下载节点）、Steam 客户端更新、Steam Deck 系统更新

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://partner.steamgames.com/doc/sdk/uploading |
| 探索时间 | 2026-12-11 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/steam-download.txt`](../../../data/services/steam-download.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 13 |
| DOMAIN-SUFFIX | 4 |
| **合计** | **17** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [steam-download.yaml](./steam-download.yaml) | classical | 17 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam-download/steam-download.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/steam-download/steam-download.yaml) |
| [steam-download_domain.txt](./steam-download_domain.txt) | domain | 17 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam-download/steam-download_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/steam-download/steam-download_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  steam-download:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam-download/steam-download.yaml
    path: ./rules/steam-download.yaml
    interval: 86400

rules:
  - RULE-SET,steam-download,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  steam-download-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/steam-download/steam-download_domain.txt
    path: ./rules/steam-download_domain.txt
    interval: 86400

rules:
  - RULE-SET,steam-download-domain,DIRECT
```


## 注意事项

- **建议直连**：Steam 按你的位置和「设置 → 下载 → 下载地区」分配下载节点，在国内会用到阿里云、腾讯云等国内节点，直连最快；走代理既慢又会消耗大量代理流量。[Steam](../steam/) 规则走代理后如果下载变慢（被分配到海外节点），到「下载地区」里选一个国内城市。
- **要写在 [Steam](../steam/) 规则之前**：Steam 客户端更新 `client-update.akamai.steamstatic.com` 也在 Steam 规则的 `steamstatic.com` 下，写在前面才能在 Steam 走代理时仍然直连下载。
- 创意工坊的模组下载大多也走 `steamcontent.com`，会随本规则直连；少数旧模组在 `steamusercontent.com`，跟 Steam 规则走。
- 不收网宿、白山云等 CDN 的别名主机（`*.8686c.com` 等，客户端不会直接访问）和海外运营商自建的缓存节点（澳洲、新西兰、俄罗斯等，国内不会分配到）。

## 数据来源

- 国内节点：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/accelerated-domains.china.conf)、[v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/steam)（带 `@cn` 的下载节点）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/SteamCN)（`SteamCN`）
- 游戏下载缓存项目：[uklans/cache-domains](https://github.com/uklans/cache-domains/blob/master/steam.txt)（LanCache 用来识别 Steam 下载流量的域名）
