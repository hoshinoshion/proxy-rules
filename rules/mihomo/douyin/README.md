<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 抖音

抖音（中国大陆版）：网页、App 接口、视频 / 图片 / 直播 CDN、抖音电商与支付，含抖音火山版、汽水音乐，以及抖音用到的字节跳动国内基础设施

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.douyin.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/douyin.txt`](../../../data/services/douyin.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 81 |
| PROCESS-NAME | 3 |
| **合计** | **84** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [douyin.yaml](./douyin.yaml) | classical | 84 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/douyin/douyin.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/douyin/douyin.yaml) |
| [douyin_domain.txt](./douyin_domain.txt) | domain | 81 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/douyin/douyin_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/douyin/douyin_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  douyin:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/douyin/douyin.yaml
    path: ./rules/douyin.yaml
    interval: 86400

rules:
  - RULE-SET,douyin,抖音
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  douyin-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/douyin/douyin_domain.txt
    path: ./rules/douyin_domain.txt
    interval: 86400

rules:
  - RULE-SET,douyin-domain,抖音
```

- 示例里的 `抖音` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 抖音是国内服务，**一般设为直连**；身在海外、想让抖音走回国节点时指向回国节点即可。
- **与 TikTok 严格分开**：本规则只收抖音专用域名和字节跳动的**国内**基础设施（`snssdk.com`、`pstatp.com`、`byteimg.com`、`zjcdn.com`、`zijieapi.com` 等），TikTok 用的海外基础设施（`ibytedtos.com`、`ibyteimg.com`、`ipstatp.com`、`isnssdk.com`、`byteoversea.com` 等）一律不收。两个规则没有重叠的域名。
- 国内基础设施也被今日头条、西瓜视频等字节跳动国内 App 使用，它们会跟着本规则走（同样是国内服务，直连没有影响）。`bytedance.com` 国内外都在用（公司官网、招聘、海外产品），两个规则都不收。
- `idouyin*`、`ihuoshan*` 虽然以 `i` 开头，但仍是国内的抖音 / 火山专用域名，和 TikTok 的 `ibyte*` 系列无关。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/douyin)（国内基础设施部分取自 [bytedance](https://github.com/v2fly/domain-list-community/blob/master/data/bytedance) 列表中抖音用到的）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/DouYin)（人工筛选：其中的 `toutiao.com`、`ixigua.com` 是今日头条、西瓜视频，未收）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（它的 tiktok 条目里的抖音和国内基础设施部分）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/ByteDance%20Ltd..json)（ByteDance 实体，只取抖音部分）
