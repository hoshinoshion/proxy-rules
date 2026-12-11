<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# X（Twitter）

X（原 Twitter）网页版、App、API、图片与视频 CDN、短链接 t.co、X 里的 Grok 入口、TweetDeck（X Pro）、Periscope 旧域名，以及 X 自有的 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://x.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| ASN | AS13414、AS35995 |
| 源文件 | [`data/services/x.txt`](../../../data/services/x.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 25 |
| IP-CIDR | 13 |
| IP-CIDR6 | 3 |
| PROCESS-NAME | 1 |
| **合计** | **43** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [x.yaml](./x.yaml) | classical | 43 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/x/x.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/x/x.yaml) |
| [x_domain.txt](./x_domain.txt) | domain | 26 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/x/x_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/x/x_domain.txt) |
| [x_ipcidr.txt](./x_ipcidr.txt) | ipcidr | 16 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/x/x_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/x/x_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  x:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/x/x.yaml
    path: ./rules/x.yaml
    interval: 86400

rules:
  - RULE-SET,x,X（Twitter）
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  x-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/x/x_domain.txt
    path: ./rules/x_domain.txt
    interval: 86400
  x-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/x/x_ipcidr.txt
    path: ./rules/x_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,x-domain,X（Twitter）
  - RULE-SET,x-ipcidr,X（Twitter）,no-resolve
```

- 示例里的 `X（Twitter）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **X 里的 Grok 跟着本规则走**：x.com 网页和 X App 里的 Grok（`x.com/i/grok`）调用的是 `x.com` / `api.x.com` 上的接口，没法和 X 拆开；独立的 Grok 网页版、App（`grok.com`）和 xAI API 在 [xAI](../xai/) 规则里。`grok.x.com` 收在 xAI 规则里，想让它跟 xAI 走同一节点时，把 xAI 规则写在本规则**之前**（本规则的 `x.com` 后缀也能匹配它）。
- IP 规则 = X 自己的 AS13414、AS35995（登记为 Twitter Inc.，只有 X 自己用）。X 的网页和 App 接口直接解析到这些 IP。没有收 AS63179：它的名字是 XAI、登记单位却是 Twitter Inc.，2026 年还看不出是 X 还是 xAI 在用，暂不归到任何一边。
- 收录了 X 自家的广告与统计域名（`ads-twitter.com`、`twitter.biz` 等）：不拦截广告时网页上的 X 像素 / 分享按钮要能加载。想拦截广告就把 [广告](../ads/) 规则放在本规则**之前**。Vine、Twitpic、Periscope 已停止服务，但旧链接和图片仍会跳转到 X，一并收录。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/twitter)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Twitter)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Twitter.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对；blackmatrix7 把 `grok.com` 放在 Twitter 里，本仓库归到 xAI）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Twitter%2C%20Inc..json)（只取 X 部分，`grok.com`、`x.ai` 归 xAI）
- 官方：[X 开发者文档](https://docs.x.com/)、[xdevplatform/xdk](https://github.com/xdevplatform/xdk)（官方 SDK，API 主机 `api.x.com`）
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS13414、AS35995，登记为 Twitter Inc.）
- 官方网页版：[x.com](https://x.com/)（每周审计读取网页及其脚本里引用的域名）
