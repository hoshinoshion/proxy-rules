<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Google

Google 全家合集：搜索、账号、Gmail、Drive / Docs、Maps、Play、Chrome / Android、Meet、Blogger、Google Cloud / Firebase、开发者平台等，含 YouTube、Google AI（Gemini 等）与 Google 官方公布的自有 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://about.google |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 包含 | [YouTube](../youtube/)、[Google AI](../google-ai/) |
| 官方 IP 列表 | [`data/ip/google.txt`](../../../data/ip/google.txt) |
| 源文件 | [`data/services/google.txt`](../../../data/services/google.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 905 |
| DOMAIN-KEYWORD | 2 |
| IP-CIDR | 300 |
| IP-CIDR6 | 98 |
| PROCESS-NAME | 3 |
| **合计** | **1310** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [google.yaml](./google.yaml) | classical | 1310 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google/google.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/google/google.yaml) |
| [google_domain.txt](./google_domain.txt) | domain | 907 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google/google_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/google/google_domain.txt) |
| [google_ipcidr.txt](./google_ipcidr.txt) | ipcidr | 398 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google/google_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/google/google_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  google:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google/google.yaml
    path: ./rules/google.yaml
    interval: 86400

rules:
  - RULE-SET,google,Google
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  google-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google/google_domain.txt
    path: ./rules/google_domain.txt
    interval: 86400
  google-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google/google_ipcidr.txt
    path: ./rules/google_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,google-domain,Google
  - RULE-SET,google-ipcidr,Google,no-resolve
```

- 示例里的 `Google` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 本规则包含 YouTube、Google AI 规则的全部内容，使用本规则时不需要再单独添加它们。想让 YouTube 或 Google AI 走不同节点（如 Gemini 等 AI 服务走美国节点），把对应的细分规则写在 Google **之前**，先匹配先生效。
- **YouTube 和 Google AI 离不开 Google 的共用域名**：登录（`accounts.google.com`）、`www.google.com`、静态资源（`gstatic.com`）、`googleapis.com` 上的通用接口、头像图片（`googleusercontent.com`）等都由所有 Google 产品共用，只收在本规则里。细分规则走别的节点时，Google 规则本身也要走代理，否则页面加载不全、无法登录。
- IP 规则 = Google 官方 [goog.json](https://www.gstatic.com/ipranges/goog.json)（Google 所有对外 IP）减去 [cloud.json](https://www.gstatic.com/ipranges/cloud.json)（Google Cloud 客户的 IP），这是 [Google 官方给出的算法](https://support.google.com/a/answer/10026322)，只剩 Google 自己的服务，不含托管在 Google Cloud 上的第三方网站。Google Meet 的音视频服务器（如 `74.125.250.0/24`、`142.250.82.0/24`）、Google 公共 DNS（`8.8.8.8`）等直接用 IP 连接的服务靠它匹配。官方列表每周自动刷新。
- 没有用 Google 的 ASN 做 IP 规则：AS15169 / AS396982 / AS43515 等都宣告了大量 Google Cloud 客户的网段（AS43515 里甚至有 Discord 的 `66.22.228.0/23`），AS36040 宣告的多是运营商机房里的 Google 缓存节点。IP 规则只在合集里提供，YouTube、Google AI 共用同一批前端服务器，没有专用 IP 段，只靠域名匹配。
- 包含 Google 自家的广告和统计域名（`doubleclick.net`、`googlesyndication.com`、`google-analytics.com`、`googletagmanager.com` 等），不拦截广告时网页上的 Google 统计 / 广告脚本要能加载，否则部分网站会卡住。想拦截广告就把 [广告](../ads/) 规则放在本规则**之前**。
- 收录了中国大陆专用的 Google 域名（`google.cn`、`g.cn`、`googleapis.cn`、`gstatic.cn`、`*-cn.com` 等，v2fly 标为 `@cn`）。它们在国内一般能直连，想让它们直连就在本规则之前加一条你自己的直连规则（如 mihomo 的 `GEOSITE,google@cn,DIRECT`）。不收拼写变体（`gogle.com` 等）和第三方网站。`web.app`、`run.app`、`appspot.com`、`firebaseapp.com`、`cloudfunctions.net` 是 Google Cloud / Firebase 上的网站托管域名，用户网站都在其下，一并走本规则。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/google)（含其 include 的 android、firebase、golang、google-play、google-scholar 等；去掉拼写变体）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Google)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Google.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Google%20LLC.json)
- 官方：[Google IP 地址范围](https://support.google.com/a/answer/10026322)（[goog.json](https://www.gstatic.com/ipranges/goog.json) − [cloud.json](https://www.gstatic.com/ipranges/cloud.json)，每周自动刷新），交叉核对 [MetaCubeX geoip](https://github.com/MetaCubeX/meta-rules-dat/blob/meta/geo/geoip/google.list)
- 官方：Google Workspace [防火墙与代理设置](https://support.google.com/a/answer/16244319)、[Meet 网络要求](https://support.google.com/a/answer/1279090)（需要放行的主机名与 Meet 媒体服务器 IP）
