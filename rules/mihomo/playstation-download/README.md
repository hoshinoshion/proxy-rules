<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# PlayStation 游戏下载

PS5 / PS4 游戏、补丁与系统更新下载（PlayStation Store 购买的游戏、游戏更新、主机固件）

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://www.playstation.com/zh-hans-cn/support/hardware/ps5/ |
| 探索时间 | 2026-12-11 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/playstation-download.txt`](../../../data/services/playstation-download.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 6 |
| DOMAIN-SUFFIX | 2 |
| **合计** | **8** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [playstation-download.yaml](./playstation-download.yaml) | classical | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/playstation-download/playstation-download.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/playstation-download/playstation-download.yaml) |
| [playstation-download_domain.txt](./playstation-download_domain.txt) | domain | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/playstation-download/playstation-download_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/playstation-download/playstation-download_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  playstation-download:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/playstation-download/playstation-download.yaml
    path: ./rules/playstation-download.yaml
    interval: 86400

rules:
  - RULE-SET,playstation-download,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  playstation-download-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/playstation-download/playstation-download_domain.txt
    path: ./rules/playstation-download_domain.txt
    interval: 86400

rules:
  - RULE-SET,playstation-download-domain,DIRECT
```


## 注意事项

- **建议直连**：PlayStation 的下载 CDN 在国内有节点（游戏下载、补丁、系统更新都是），直连最快；走代理既慢又会消耗大量代理流量（PS5 游戏动辄几十 GB）。
- **要写在 [PlayStation](../playstation/) 规则之前**：下载主机也在 `playstation.net` 下，写在前面才能在 PSN 走代理时仍然直连下载。
- 只收下载用的具体主机，不收整个 `dl.playstation.net`（主机界面的 `*.rnps.dl.playstation.net` 等也在下面，它们跟 PlayStation 规则走）。

## 数据来源

- 国内节点：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/accelerated-domains.china.conf)（`gs2`、`gst`、`sgst`、`vulcan` 与国行系统更新 `dcn01`）
- 游戏下载缓存项目：[uklans/cache-domains](https://github.com/uklans/cache-domains/blob/master/sony.txt)（LanCache 用来识别 PlayStation 下载流量的域名）
- 社区：[PS5 Developer Wiki：Online Connections](https://www.psdevwiki.com/ps5/Online_Connections)（下载主机的用途，人工核对）
