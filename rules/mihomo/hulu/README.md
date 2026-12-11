<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Hulu（美国）

美国 Hulu（迪士尼旗下）网页、App 接口、图片与视频 CDN，含 Hulu + Live TV

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.hulu.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/hulu.txt`](../../../data/services/hulu.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 7 |
| PROCESS-NAME | 1 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [hulu.yaml](./hulu.yaml) | classical | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/hulu/hulu.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/hulu/hulu.yaml) |
| [hulu_domain.txt](./hulu_domain.txt) | domain | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/hulu/hulu_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/hulu/hulu_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  hulu:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/hulu/hulu.yaml
    path: ./rules/hulu.yaml
    interval: 86400

rules:
  - RULE-SET,hulu,Hulu（美国）
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  hulu-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/hulu/hulu_domain.txt
    path: ./rules/hulu_domain.txt
    interval: 86400

rules:
  - RULE-SET,hulu-domain,Hulu（美国）
```

- 示例里的 `Hulu（美国）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **Hulu 只在美国提供服务，请把本规则指向美国节点。**
- 日本的 Hulu 是日本电视台旗下 HJ Holdings 运营的另一个服务，基础设施完全不同，见「Hulu（日本）」规则（`hulu-jp`）。
- Hulu 正在并入 Disney+：美国的 Disney+ App 里已经可以看 Hulu 的全部内容，播放走 Disney 的基础设施（`bamgrid.com` 等，在「Disney+」规则里）。在 Disney+ App 里看 Hulu，Disney+ 规则也要指向美国节点。
- 本规则含 `hulu.playback.edge.bamgrid.com`，它同时被 Disney+ 规则的 `bamgrid.com` 覆盖；两者指向不同节点时，请把本规则放在 `disney-plus` **前面**。
- 未收录 v2fly 里大量的 Hulu 拼写变体 / 品牌保护域名（如 `hoolu.com`、`hu1u.com`、`huluitaly.com`），以及 `conviva.com`、`omtrdc.net` 等第三方统计服务。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/hulu)（不收拼写变体和日本 Hulu 的 `hulu.jp`）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/HuluUSA)（`HuluUSA`）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Hulu.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（交叉核对）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `hulu`）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/The%20Walt%20Disney%20Company.json)（只取 Hulu 部分）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Hulu 地区检测用的 `auth.hulu.com`）
- 官方网页版：[www.hulu.com/welcome](https://www.hulu.com/welcome)（每周审计读取网页及其脚本里引用的域名）
