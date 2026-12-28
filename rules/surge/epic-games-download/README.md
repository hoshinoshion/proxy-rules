<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Epic Games 游戏下载

Epic Games 启动器下载游戏、更新和虚幻引擎时使用的 CDN（腾讯云国内节点，以及 Akamai、Fastly、CloudFront、Cloudflare 节点）

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://store.epicgames.com/download |
| 探索时间 | 2026-12-28 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/epic-games-download.txt`](../../../data/services/epic-games-download.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 11 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [epic-games-download.list](./epic-games-download.list) | RULE-SET | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/epic-games-download/epic-games-download.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/epic-games-download/epic-games-download.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/epic-games-download/epic-games-download.list,DIRECT
```


## 注意事项

- **建议直连**：Epic 在国内有腾讯云下载节点，启动器在多个 CDN 中选择下载来源，直连时能用到国内节点；走代理既慢又会消耗大量代理流量。
- **要写在 [Epic Games](../epic-games/) 规则之前**：`download.epicgames.com`、`cloudflare.epicgamescdn.com` 等下载主机也在 Epic Games 规则的域名下，写在前面才能在 Epic Games 走代理时仍然直连下载。
- 启动器先通过 `launcher-public-service-prod06.ol.epicgames.com` 取得下载节点列表，这个接口在 Epic Games 规则里。Epic Games 规则走代理时可能分配到海外节点；下载慢的话，在两条规则之前加一条该域名的直连规则。
- 不收 `cdn1.epicgames.com`、`cdn*.unrealengine.com`：它们主要提供商店和官网的图片，随 Epic Games 规则走。

## 数据来源

- 官方：[Epic Games 支持：需要加入白名单的域名](https://www.epicgames.com/help/technical-support-c-36624475/c-Trending_0/which-domains-need-to-be-whitelisted-to-reach-the-epic-servers-a15422130)（`epicgames-download1.akamaized.net`，人工核对）
- 国内节点：[v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/epicgames)（带 `@cn` 的腾讯云节点）、[ACL4SSR 的讨论](https://github.com/ACL4SSR/ACL4SSR/issues/280)（人工核对）
- 游戏下载缓存项目：[uklans/cache-domains](https://github.com/uklans/cache-domains/blob/master/epicgames.txt)（LanCache 用来识别 Epic 下载流量的域名）
