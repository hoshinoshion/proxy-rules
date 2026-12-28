# 规则审计：数据来源与校验方法

规则的准确性靠三件事保证：**多个来源交叉对比**（减少遗漏和误收，来源包括通用规则仓库、各服务的专门列表和官方网页版）、**归属验证**（单一来源的域名用 CNAME、ASN、NS、证书、RDAP 确认属于该服务）、**DNS 存活检查**（发现失效或转手的域名）。另外，用户发来的请求日志用来补上所有列表都漏掉的域名。这些检查由 [`scripts/audit.py`](../scripts/audit.py) 完成，GitHub Actions 每周一自动运行一次，有结果就开 PR 给你审，**从不自动合并**。

## 数据来源

| 来源 | 用途 | 来源组 |
| --- | --- | --- |
| [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community) | 各服务域名 | v2fly 系 |
| [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat) | mihomo 官方组织维护的 geosite / geoip，按服务分文件 | v2fly 系 |
| [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) | 各服务的 Surge 规则 | v2fly 系 |
| [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR) | 各服务的 Clash 规则（更新较少，主要用于佐证） | ACL4SSR |
| [SukkaW/Surge](https://github.com/SukkaW/Surge) | 流媒体规则（`Source/stream.ts`，含 Netflix、Spotify）；AI、Apple 等服务的单独列表（`Source/non_ip/*.conf`，用 `extra` 引用） | Sukka |
| [DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar) | 按公司整理的自有域名（`entities/<公司>.json` 的 `properties`），用来发现公司名下、代理规则列表没收录的域名 | DuckDuckGo |
| [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry)（`services.json`） | 按服务整理的域名（AdGuard Home「屏蔽服务」功能用的数据），用服务 ID 选取。2026-12 实测它的 Meta 部分照搬了 v2fly（含几百个品牌保护域名），所以算 v2fly 系 | v2fly 系 |
| [Prowlarr/Indexers](https://github.com/Prowlarr/Indexers) | Prowlarr 的 BT / PT 站点定义（`definitions/` 下最新版本目录），每站有公开 / 私有、语言和现用域名。中文站按 `language: zh-*` 区分，`.edu.cn` 也算中文站，半私有（开放注册的论坛式 BT 站）算公开站。Jackett 的站点定义与它同源（2026-12 实测只多 11 个主机，多是代理镜像），不再单独接入 | Prowlarr |
| [PT-depiler](https://github.com/pt-plugins/PT-depiler) | PT 助手 Plus 后继项目的站点定义（`src/packages/site/definitions/*.ts`），中文 PT 站最全，有现用域名、旧域名（`legacyUrls`）和关站标记（`isDead`，维护者会参考 [savept.icu](https://savept.icu/) 等站点目录）。没有语言字段：Prowlarr 也收录的站点按 Prowlarr 的语言；其余时区 +0800、没写时区的 NexusPHP 站或站名含汉字的算中文站（少数例外写在 `sources.py` 的 `PTD_NOT_ZH`） | pt-plugins |
| [pt-plugins/monitor](https://github.com/pt-plugins/monitor) | 基于 PT-depiler 站点列表的可用性监控（[状态页](https://pt-plugins.github.io/monitor/)），读取 `data/uptime/` 最近 28 天的探测记录。监控从 GitHub Actions 探测，屏蔽海外 IP 的站点也显示不可用，所以只列在运行摘要里供参考 | （只用于关站检查） |
| 官方网页版（`extra` 的 `web` 格式） | 打开服务的官方网页，读取网页和它加载的脚本里写着的域名，用来发现新接口、新 CDN 域名 | 官方网页版 |
| 各服务的官方资料、专门的社区列表与工具（`extra`） | 如 Telegram 官方 IP 列表、Discord 官方 API 文档、特斯拉官方 SDK、AdGuard 屏蔽服务列表、动画疯下载器、蔚蓝档案的资源下载器和私服抓包转发列表、YouTube 开源客户端（yt-dlp、NewPipe）、各视频网站的下载与直播工具（yt-dlp 的提取器、streamlink 的插件、wbt5/real-url、Crunchyroll 下载器 [multi-downloader-nx](https://github.com/anidl/multi-downloader-nx)）、Gemini CLI 与 Gemini API SDK、各 AI 服务的官方 SDK 与文档（OpenAI Codex、Anthropic 官方入站 IP 与 Claude Code 网络配置、xAI SDK 与 Grok Build 网络配置、Perplexity、OpenRouter）、X 官方 SDK（xdk）、GitHub 官方 [meta 接口](https://api.github.com/meta)（未登录时 Actions 的共用 IP 常被限流，审计会自动带上 `GH_TOKEN` / `GITHUB_TOKEN`）与 [GitHub520](https://github.com/521xueweihan/GitHub520)、AI 分流规则 [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules)、流媒体解锁检测脚本 [RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)、流媒体合集的对照列表（blackmatrix7 的 GlobalMedia / ChinaMedia、ACL4SSR 的 ProxyMedia / ChinaMedia，用来发现还没有单独规则的服务）、yt-dlp 的提取器、Qobuz 下载器、DMM GAME PLAYER 开源启动器、Apple 官方[企业网络文档](https://support.apple.com/en-us/101555)（各服务需要放行的主机名）、[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list) 的 `apple.china.conf`（在国内有 CDN 节点的 Apple 主机）与 `accelerated-domains.china.conf`（Steam、PlayStation 的国内下载节点）、游戏主机的社区资料（[SwitchBrew](https://switchbrew.org/wiki/Domains)、[kinnay/NintendoClients](https://github.com/kinnay/NintendoClients/wiki/Server-List)）、游戏下载缓存项目 [uklans/cache-domains](https://github.com/uklans/cache-domains)（LanCache 用来识别 Steam、PlayStation、任天堂、Epic Games、Rockstar Games 下载流量的域名）、公开 Tracker 列表（[ngosang/trackerslist](https://github.com/ngosang/trackerslist)、[XIU2/TrackersListCollection](https://github.com/XIU2/TrackersListCollection)）、Thunderbird 自动配置邮箱用的 [ISPDB](https://github.com/thunderbird/autoconfig/tree/master/ispdb)（各邮箱的 SMTP / IMAP / POP 主机名）、局域网规则的对照列表（[ACL4SSR LocalAreaNetwork](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/LocalAreaNetwork.list)、按 IANA 特殊用途地址登记表生成的 [Loyalsoldier/geoip private](https://github.com/Loyalsoldier/geoip/blob/release/text/private.txt)），见各规则的 `extra` | 按 `family` 分组 |
| [Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules)、[StevenBlack/hosts](https://github.com/StevenBlack/hosts)、[anti-AD](https://github.com/privacy-protection-tools/anti-AD)、[AdGuard DNS filter](https://github.com/AdguardTeam/AdGuardSDNSFilter)、v2fly `category-ads-all` | 核对广告规则 | 各自一组 |
| [ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks) | ASN 对应的 IP 段（BGP / RIR 数据，每日更新） | — |
| 服务官方公布的 IP 列表（源文件的 `ip-list`） | 如 Google 的 [goog.json](https://www.gstatic.com/ipranges/goog.json) 减去 [cloud.json](https://www.gstatic.com/ipranges/cloud.json)（[官方算法](https://support.google.com/a/answer/10026322)）。由 `scripts/update_asn.py` 每周和 ASN 一起刷新进 `data/ip/`，变化出现在审计 PR 的文件改动里。适合 ASN 里混有云客户网段、不能直接用 ASN 的公司 | — |
| 权威 DNS（NS 记录）、[RDAP](https://rdap.org)（WHOIS 的新标准） | 单一来源域名的归属验证：NS 设在本服务自家 DNS 上，或注册人是本服务的公司 | — |
| Cloudflare、Google 的 DNS-over-HTTPS；国内的阿里 DNS、腾讯 DNSPod | DNS 存活检查（海外解析不到时用国内解析器交叉确认） | — |

**来源组**：MetaCubeX 的 geosite 由 v2fly 编译而来，blackmatrix7 也合并了 v2fly 的数据，三者实际上高度重合，AdGuard 屏蔽服务列表的 Meta 部分也是照搬 v2fly，所以交叉对比时算作**同一票**。另外，拼写变体（如 `facbook.com`）即使多个来源组都收录也不直接加入，一律交给单一来源验证排除。否则 v2fly 里几百个 Facebook 品牌保护域名（如 `facebok.com`）会因为被抄录了几次而显得「多个来源都认可」。

每个规则对应哪些上游文件，写在 [`data/audit/upstreams.json`](../data/audit/upstreams.json)：

```json
"netflix": {
  "sources": {"v2fly": "netflix", "metacubex": "netflix", "blackmatrix7": "Netflix", "acl4ssr": "Netflix", "sukka": "Netflix"},
  "owner": ["Netflix"],
  "asn_owner": ["netflix", "nflx", "as-ssi"],
  "min_votes": 2
}
```

| 字段 | 含义 |
| --- | --- |
| `sources` | 来源名 → 该来源里的文件名 / 服务名。v2fly 的文件名可以带属性筛选：`category-speedtest@cn` 只取带 `@cn` 的条目，`category-speedtest@-cn` 只取不带 `@cn` 的条目（拆国内、国外两个规则时用）；多个文件用 `+` 连接取并集，如 `category-anticensorship+category-vpnservices`。可用来源见 `scripts/sources.py` 的 `SOURCES`。通用列表没有该服务时可以省略，只用 `extra` |
| `extra` | 该服务专门的其他来源，任意 URL，每项含 `title`、`url`、`page`（给人看的页面）、`format`（`classical` / `mihomo-domain` / `hosts` / `plain-suffix` / `adblock` / `text` / `ip-list` / `web`）、`family`（来源组，默认用 `title`；同一批人维护或互相抄录的来源写同一个组）。`text` 格式从文档或代码里提取主机名，必须配 `match` 正则只保留相关的域名；`ip-list` 是每行一个 IP 段的列表（也可以是 Markdown 文档，不是 IP 段的行会被跳过）。任何格式都可以加 `section`，只取页面里的一节：`["开始标记", "结束标记"]` 取两个标记之间的文本；只写开始标记且它是 Markdown 标题（如 `["## Inbound IP addresses"]`）时，取到下一个同级或更高级标题为止，不受各节先后顺序影响（Anthropic 文档把「出站 IP」挪到「入站 IP」前面后，旧写法曾把「已停用 IP」一节误当成入站 IP）。找不到任一标记时这个来源报错，说明页面结构变了。服务官方发布的 IP 列表（如 Telegram 的 `cidr.txt`）加 `"official_ip": true`：其中本规则没覆盖的网段会写进审计 PR 的报告（其他来源的 IP 段只列在运行摘要里）。`web` 格式见下方「官方网页版」 |
| `owner` | RDAP 注册人里应包含的公司名（如 `Meta Platforms`），用于验证单一来源域名的归属。要写得够具体：TikTok 与抖音、特斯拉国际与中国分开维护，不要写共同的母公司名。子规则与所属合集共用 |
| `asn_owner` | ASN 登记信息里应包含的关键词，不含时提示 ASN 可能易主 |
| `min_votes` | 至少几个来源组收录就直接加入（仍需 DNS 能解析），默认 2；不足的走「单一来源验证」 |
| `brands` | 品牌词，用于识别仿冒 / 品牌保护域名 |
| `mode: "verify"` | 只核对现有条目，不增加（广告规则用） |
| `mode: "region"` | 地区兜底规则 `cn` / `intl`：不由 `audit.py` 审计，由 `scripts/update_region.py` 按上游同步，见下方「地区兜底规则」；`extra` 只用来记录来源 |
| `mode: "category"` | 分类规则（测速、IP 查询、媒体、加密货币、邮件、PT 站、Tracker 等，收录许多不相关公司的域名）：多来源一致的照常加入；单一来源的无法按公司验证归属，不做归属验证、不进「待你决定」，只列在运行摘要里，需要时手动加入 |
| `trusted` | 分类规则里逐站维护、可直接信任的来源组（BT/PT 规则的 `prowlarr`、`pt-plugins`）：只有它们一家收录的站点也直接加入，解析不到的由 DNS 检查剔除 |
| `retired: true` | BT/PT 规则：对照 PT-depiler 的关站标记、旧域名和 monitor 的可用性记录。已关站、且同一注册域名下没有站点在用的条目列入「待你决定」；旧域名（旧种子的 Tracker 可能还在用）和监控长期不可用的只进运行摘要；这些域名也不会被当作新站加入 |

## 选择数据源

新增规则或复查已有规则时，要针对**这个服务**广泛寻找最合适的数据源，而不是只从上表里已经用过的来源中找。按可信度大致排序：

1. **官方文档**：网络 / 防火墙放行要求、给 ISP 的说明、开发者文档里写明的域名或 ASN（如 Netflix 的 Open Connect 说明、Meta 开发者支持建议按 AS32934 放行）。
2. **公司域名归属数据**：DuckDuckGo Tracker Radar 的公司实体，列出公司名下的可注册域名。只说明「属于这家公司」，不代表是该服务的流量，收录前仍要按下面的规则排除停用品牌、开源项目官网等。
3. **专门维护该服务或游戏的社区项目**：专门的分流规则、资源下载器、私服或抓包工具里的服务器地址（游戏类往往比通用规则仓库更全、更新更快）。
4. **通用规则仓库**：v2fly、blackmatrix7、ACL4SSR、SukkaW 等。
5. **抓包**：用户提供的请求日志（见下方「抓包补充」）。

找到的来源：

- 能稳定下载（GitHub raw 文件等）、内容只和该服务相关或可用正则筛出的，加进 `upstreams.json`（`sources` 或 `extra`），每周审计会自动对比；
- 只能人工查看的（官方帮助页、论坛帖子）在规则源文件的 `@source` 里注明，作为人工核对依据；
- 不合适的来源（混入大量第三方共用 IP、个人配置里夹带无关域名等）不加入，并在 PR 里说明原因；
- 所有用到的来源都写进规则源文件的 `@source`，构建时会出现在规则的 README 里。

## 检查内容与处理方式

| 检查 | 会自动写进 PR | 只列在报告里 |
| --- | --- | --- |
| 多来源对比 | 至少 2 个来源组都收录、DNS 能解析、且不在其他规则和忽略清单里的域名 | 上游的关键词规则；上游有、本仓库 ASN 没覆盖的 IP 段；只有本仓库收录的条目 |
| 单一来源验证 | 只有 1 个来源组收录、但自动验证确认属于该服务的域名（见下节） | 域名有效但无法确认归属的，列为「待你决定」 |
| 官方网页版 | 从不自动增加：归属已确认的列入「待你决定」（只在网页里出现，不一定是该服务的流量，要人工决定放进哪个规则） | 无法确认归属的（多是网页引用的第三方统计、支付、字体等服务）只列在运行摘要的详细报告里 |
| DNS 存活 | 海外（Cloudflare、Google）复查后都返回 NXDOMAIN，**且国内（阿里、DNSPod）也确认不存在**时删除（见下方「国内交叉确认」）：`domain` 条目，以及本身就是可注册域名（如 `example.com`）的 `suffix` 条目 | 子域名形式的 `suffix` 条目（如 `ad.xiaomi.com`）解析不到：不少 CDN 的权威 DNS 对「只有下级记录」的名字也回 NXDOMAIN，所以只报告；域名服务器指向停放服务（可能已过期转手）；NXDOMAIN 数量异常、或国内解析器无响应时一律不删 |
| 广告规则核对 | 从不自动增加 | 已经不在任何上游广告列表里的条目 |
| ASN 归属 | — | ASN 登记的组织名对不上 |
| v2fly 的 `@ads` / `@telemetry` 条目 | 从不自动增加 | 没被任何规则和忽略清单覆盖的，列为「待你决定」：服务自己的统计、错误上报、自家广告主机就收录，第三方广告平台就加进忽略清单 |

### 第三方平台上的服务专属主机

多家公司共用的平台（Sentry、Adobe Analytics、Conviva、AppsFlyer、Zendesk、Limelight 等 CDN、Evergent 等计费服务）只排除平台本身（写进忽略清单）。挂在这些平台上、只属于某个服务的主机，无论是统计、归因、错误上报、隐私同意页，还是 CDN、计费、客服，都收进该服务的规则（如 OpenAI 的 `o33249.ingest.sentry.io`、HBO Max 的 `hbomaxdash.s.llnwi.net`）：服务走代理而这些主机直连时，可能触发风控、上报失败反复重试或播放卡住。

### 单一来源的域名怎么处理

不同仓库各自收录的有效域名不会因为「只有一家收录」就被漏掉，而是逐个自动验证：

1. **排除仿冒**：拼写变体（如 `facebok.com`、`instagran.com`，与品牌词只差几个字母）直接排除，不进待审清单。
2. **DNS**：解析不到的不收。
3. **验证归属**，满足任意一条即可：
   - CNAME 指向本服务已收录的域名（如 `xxx.com → star.c10r.facebook.com`）；
   - 解析到的 IP 在本服务或所属合集的 ASN 网段内（如 Facebook 的域名解析到 Meta 的 AS32934）；
   - 域名的权威 DNS 服务器（NS 记录）是本服务自己的（如 `facebookhome.info` 的 NS 是 `a.ns.facebook.com`）。只有域名所有者能这样设置；用 Cloudflare、AWS 等公共 DNS 的证明不了；
   - 该域名 443 端口的证书里写着本服务已收录的其他域名；
   - RDAP 登记的注册人是本服务的公司（`owner`）。多数域名做了隐私保护，查不到就跳过这一条。

   NS 和 RDAP 只能证明域名归这家公司所有，不能证明在用。含品牌词、又只有这两种证据的域名正是品牌保护域名的特征，仍按第 4 步排除。
4. **排除品牌保护域名**：公司为防仿冒注册的域名也指向自家服务器，但只做跳转。验证通过的再访问一次首页（跟随跳转），最终跳到主站的（如 `facebook-corp.com → www.facebook.com`）视为品牌保护；另外，如果 10 个以上候选域名解析到同一个 IP（如 Meta 的 `57.144.x.141`），也按品牌保护的嫌疑处理。注意这只是旁证：2026-12 实测 Meta 的这个 IP 同时也是主站入口 `star.c10r.facebook.com` 的地址，`api.muse.ai` 这样的功能接口也解析到它，所以单凭 IP 不能断定是跳转服务器。
   **但排除之前先探测子域名**：根域名只跳转，不代表子域名不提供服务（`muse.ai` 首页跳转，`api.muse.ai` 却是 Muse 的接口）。审计会查询常见子域名（`api`、`app`、`www`、`graph`、`gateway`、`auth`、`cdn`、`ws` 等 30 多个）和任一来源里出现过的该域名的子域名，只要有子域名解析到与根域名、泛解析、跳转服务器都不同的地址，就不排除，改列入「待你决定」并写明是哪个子域名。根域名没有地址记录（只有下级域名在用）的候选也同样探测，不再直接当作「解析不到」。
5. 结果：
   - 验证通过、不是单纯跳转 → **自动加入**，行尾注明证据；
   - 含品牌词（如 `buy-instagram-followers.com`）但无法证明归属，或属于品牌保护 → 排除；
   - 不含品牌词、但属于品牌保护（多是收购来的旧品牌，如 `friendfeed.com`）→ 列入「待你决定」；
   - 其余解析正常但无法确认归属的（比如托管在 GitHub Pages、Vercel 上的项目官网）→ 列入审计 PR 的 **「待你决定」**，你确认后加入规则或加进忽略清单。

被排除的域名列在 Actions 运行摘要里，方便抽查。

自动加入的条目会放在源文件末尾的「自动发现 <日期>」小节里（多来源一致和单一来源已验证分两节），并在行尾注明来源，方便审核。

**PR 里的报告**（[`reports/audit.md`](../reports/audit.md)）只列需要处理的内容；单一来源、关键词、IP 段等参考信息在 Actions 运行的摘要页里（PR 正文有链接）。

### 忽略清单的复查

忽略清单里的一行会连带忽略这个域名的**所有子域名**，判断错了就会一直漏掉，而且不会有任何提示。`muse.ai` 曾被当作品牌保护域名写进忽略清单，Meta 官方 SDK 里的 `api.muse.ai` 因此一直被静默跳过。现在：

- **每周复查**：对忽略清单里的每个可注册域名（现有条目写进清单表示「保留」，不复查）重新探测子域名，有在用的子域名就列进报告的「忽略清单复查」，并开 PR 提醒。
- **来源列出的子域名不再静默跳过**：任一来源明确列出某个被忽略域名的子域名（如 SDK 里写着 `api.muse.ai`），会列进该规则的报告。
- **人工确认后消音**：确认这些子域名与服务无关，就在忽略清单该行的注释里写上 `子域名已复查：www、api`（列出已确认的子域名前缀），以后只有出现新的在用子域名才会再提示。
- **其他产品 / 共用域名不复查**：排除的不是品牌保护域名，而是其他公司、同公司的其他产品或多方共用的域名（如 TikTok 规则排除的 `capcut.com`、巴哈姆特规则排除的 `hinet.net`），它们的子域名本来就在用，注释里写「不复查」即可跳过每周复查。

## 新增规则检查清单

添加规则（或给已有规则拆出子规则、重新探索已有规则）时逐项确认，PR 模板里有同样的清单：

1. **审计覆盖**：在 `upstreams.json` 里配置该规则的 `sources` / `extra`，没有通用来源也要用 `extra` 配上专门来源。规则缺少审计配置或 `@source` 时 `build.py --check`（CI）会报错。
2. **数据源**：按上面「选择数据源」广泛查找，至少看一份官方资料（官方文档、官方 SDK / 开源客户端里的服务器地址、帮助中心的网络要求）。
3. **产品现状**：用该服务的名字搜索最近的新闻和官方公告，确认有没有新产品、新网页版或改名（如 Muse 用了 `muse.ai`），这些新域名往往还没进任何规则仓库。
4. **对照忽略清单**：搜索 `data/audit/ignore.txt` 里有没有该服务相关的域名或品牌词。之前因为「只跳转 / 品牌保护」被排除的域名，现在可能已经是新产品的域名，要重新判断。
5. **不要只看根域名**：判断一个域名是否在用时，同时看常见子域名（`api.`、`app.`、`www.`、`gateway.` 等）和官方 SDK / 文档里出现的具体主机名。
6. **实测**：用 `dry_run` 手动运行一次审计（`only` 填新规则名只审计它们，几分钟就能跑完），检查新规则的 DNS（云端环境没有 DNS），看「待你决定」和「忽略清单复查」里有没有相关条目。
7. **探索时间**：源文件写上 `@explored: <当天日期>`（`YYYY-MM-DD`，北京时间）；重新探索已有规则后也改成当天日期。规则见[根目录 README「维护流程」](../README.md#维护流程)。
8. **代理规则宁多勿漏**：走代理的规则里多收一个确认属于该公司、但用不到的域名几乎没有代价；漏掉一个在用的域名会直接导致服务异常。所以对**已确认属于该公司**的域名，拿不准时倾向于收录；广告（REJECT）规则相反，拿不准时不收。

## 审核审计 PR

1. 看 PR 正文里的报告和文件改动。
2. DNS 异常但确认要保留的现有条目：同样写进忽略清单（如 `ads,ad.xiaomi.com`、只在局域网内由路由器解析的 `lan,router.asus.com`），以后不再提示，也不会因 NXDOMAIN 被自动删除。
3. 不该收录的条目：在 PR 里删掉那一行，并在 [`data/audit/ignore.txt`](../data/audit/ignore.txt) 里加一行，格式为 `<规则 ID 或 *>,<域名>  # 原因`，以后就不会再被提议。
4. 「待你决定」的域名：确认属于该服务就手动加进 `data/services/<规则>.txt`，否则加进忽略清单。
5. 修改源文件后记得运行 `python3 scripts/build.py` 重新生成 `rules/`。
6. 合并。

### 官方网页版

上游列表互相抄录，2026-12 对比发现 AdGuard 屏蔽服务列表和现有规则相比已经几乎没有新东西（Netflix、Spotify 一条不缺，缺的都是已失效或品牌保护域名）。新接口、新 CDN 域名最早出现在服务自己的网页里，所以审计会打开 `extra` 里 `format: "web"` 的官方网页：

```json
{"title": "官方网页版（www.netflix.com）", "family": "official-web", "format": "web",
 "url": "https://www.netflix.com/", "page": "https://www.netflix.com/"}
```

- 读取网页本身和它加载的脚本（同站脚本优先，最多 40 个，每个页面总共最多 2 分钟），只从字符串、URL 里提取主机名，并且顶级域必须真实存在（排除 `e.default` 这类代码里的属性名）。可选 `more`（再读几个页面）、`scripts`（正则，只读匹配的脚本）、`follow`（正则：顺着已读页面里的同站链接，再读路径匹配的子页面，如帮助中心、支持设备、下载页；最多 8 个，可用 `follow_max` 改）、`cookie`（只用于网站自己的年龄确认这类公开设置，如 FANZA 的 `age_check_done=1`，不放登录凭据）。
- 首页往往只是营销页，接口和视频 CDN 域名更常出现在帮助中心、支持设备、播放器页面和页脚链接的其他官方域名里，所以新规则要把这些页面写进 `more`，或者配置 `follow`。只读到一部分页面时，读不到的页面会列进运行摘要的错误里（整个来源失败才算获取失败）。
- 网页里有大量第三方服务（统计、支付、字体、客服），所以这类来源是「安静」的：无法确认归属的只列在运行摘要的详细报告里；归属确认了的也不自动加入，列入「待你决定」，由人决定是否需要、放进哪个规则（比如 Meta 网页里的 `metacareers.com` 属于 Meta，但不是 Facebook 的流量）。
- 用项目自己的 User-Agent 访问，不伪装浏览器；有机器人验证（Cloudflare 等质询页、403）的网页不配置，**不绕过**。2026-12 实测可以读取、已配置的：Netflix、Spotify、Facebook、Messenger、Instagram、WhatsApp、Threads、Meta Quest、Telegram、Discord、TikTok、特斯拉中国、蔚蓝档案日服、Disney+、Hulu（美国 / 日本）、HBO Max、Prime Video、DMM、FANZA（带年龄确认 cookie）、ViuTV、Viu（只有首页，没有脚本）、Qobuz、哔哩哔哩、BStation、斗鱼、Google、YouTube、Google AI、OpenAI、Anthropic、X、xAI、Perplexity、OpenRouter、GitHub、Apple、Apple TV、Apple Music、Apple Podcasts、App Store、iCloud、115 网盘、PikPak、群晖（国际 / 中国）、vivo（www.vivo.com.cn）、Microsoft、Microsoft Copilot、必应、Xbox、Steam、蒸汽平台、PlayStation、Nintendo（www.nintendo.com、www.nintendo.co.jp）、Wikipedia、百度网盘、阿里云盘、夸克网盘、123 云盘、天翼云盘、中国移动云盘、蓝奏云、迅雷、Dropbox、MEGA、TeraBox、Proton、Box（下载页、价格页返回 403，只读首页、登录页和帮助页）、pCloud、Yandex、JetBrains（www.jetbrains.com、kotlinlang.org）、JetBrains（中国）、Epic Games（Fab、开发者文档、Fall Guys 等子站；主站、商店与虚幻引擎官网返回 403）、Rockstar Games（官网、商店、登录页与 Cfx.re）、铁威马（国际站、帮助中心、账号与开发者平台；中国站由脚本渲染，读不到内容，不配置）；读取不了、没有配置的：Meta AI、抖音、特斯拉国际、巴哈姆特、蔚蓝档案国际服、虎牙（网页读到 0 个脚本）、PayPal、vivo 海外站（www.vivo.com）、Microsoft 365（outlook.live.com）、Reddit（对脚本返回 403 Blocked）、Red Pocket、Ultra Mobile（都返回 403）、MediaFire（返回 403）、17LIVE、KKTV（返回 403）、ITVX（超时）、claude.ai（返回 403，Anthropic 改靠官方文档）。HBO Max、Discovery+、Perplexity 的首页 2026-12 起对脚本返回 403，改读帮助中心或文档站；Foxtel 首页经常超时，改从 Kayo 官网读起。分类规则（测速、IP 查询、媒体、翻墙工具、加密货币、邮件、BT / PT）收录的是许多网站，不配置官方网页版。没有独立网页、靠所属合集或专门来源覆盖的子规则（GitHub Copilot、Apple Intelligence、Apple News、TestFlight、Apple 系统更新、Apple 推送、微软中国、Windows 更新与微软下载、OneDrive、Steam 游戏下载、PlayStation 游戏下载、Epic Games 游戏下载、JetBrains AI）也不配置。
- 网页版只能发现网页用到的域名，App 专用的接口仍要靠专门来源和请求日志（见下方「抓包补充」）。

### 为什么不用证书透明日志

2026-12 曾用证书透明日志（crt.sh、Cert Spotter）找同一张证书里的其他域名，最后放弃，因为：

- **crt.sh 慢且不稳定**：单个请求常要 5～10 秒，约一半请求 502、404 或超时；3 个并发就被限流，只能逐个查，一次审计要 25～34 分钟，占总耗时的八成以上。它的数据库接口按域名查询会超过服务器的 50 秒语句时限。
- **Cert Spotter 额度不够**：大服务的证书数量太大（`netflix.com` 含子域名有 1 万多张未过期证书，每天新增约 200 张），未登录的免费额度（每小时一百多次查询）第一次拉取就用完了。
- **收获小**：证书里的新域名只能报告、不能自动加入（大量是品牌保护域名和 CDN 共用证书），仍要人工逐个判断，投入和收获不成比例。

现在找遗漏改用：官方网页版、各服务的专门来源（官方 SDK、文档、社区列表）、用户的请求日志。证书仍用于**归属验证**：候选域名 443 端口的证书里写着本服务已收录的域名，就算属于该服务（只连一次，不查证书日志）。

### 运行耗时

去掉证书透明日志后，一次完整审计主要花在 DNS 存活检查、子域名探测和官方网页读取上：

- **子域名探测并发**：单一来源验证和忽略清单复查要对几百个域名各探测 30 多个常见子域名，现在同时探测 4 个域名；同一次运行里同一个名字只查一次 DNS、只访问一次首页。
- **RDAP 限速**：rdap.org 有频率限制，归属验证里的 RDAP 查询最多同时 2 个、间隔 1 秒，只对前几步都没能确认归属的候选查询。
- DNS 存活检查、上游列表、官方网页**每次都重新查，不缓存**，避免用旧结果误删、漏加。

- **网页版第三方简查**：只在官方网页版里出现、又不含品牌词的候选（统计、支付、嵌入内容等第三方域名），结果本来只进运行摘要，所以只看 CNAME、IP、NS，不连证书、不查 RDAP，根域名没有地址也不探测子域名。
- **判定结果缓存**：单一来源候选没加入规则的判定（待你决定、品牌保护、解析不到、网页版第三方）记在 `audit-cache` 分支的 `verdicts.json` 里，有效期随机 21～35 天（错开到期时间），期间不重新验证；候选的来源变了（比如又被新来源收录）就马上重新验证。已有规则的 DNS 存活检查、多来源对比仍每周全查。想全部重查就删掉 `audit-cache` 分支。用 `only` 只审计部分规则时（新增规则、重新探索），这两项都不用：全部完整验证，网页版里属于本公司的域名（如 Bing 页面里微软的 footprintdns.com）照样进「待你决定」。

2026-12-14 实测（76 个规则，改之前）：多来源对比约 8 分钟，DNS 存活检查约 2 分钟，单一来源归属验证 50 分钟以上，超过了当时 60 分钟的任务上限。openrouter、apple-podcasts、instagram 三个规则就占 17 分钟，大部分是网页版第三方域名。所以加了上面两项，任务上限也改为 120 分钟留余量。

运行摘要末尾的「运行耗时」列出各阶段用时，日志里以 `[耗时]` 开头的行也是。

### 规则规模扩大后的方案（计划，分步实施）

现在的耗时大体随条目数线性增长。按 2026-12 的实测速度（DNS 每秒约 5～8 个域名），如果以后有上千个规则、总共约 20 万条，全量检查一次 DNS 要 4～7 小时，超过 GitHub Actions 单个任务 6 小时的上限。所以规模扩大前要按下面的顺序改，每一步都不减少检查内容，只是把「每周全查一遍」改成「新条目马上查，旧条目轮流查」：

1. **分层**：几千上万条的大型规则（广告、地区直连等）以上游为准，只核对和上游的差异，每周抽样几百条查 DNS 监控上游质量，不逐条深度验证（广告规则现在的 `mode: verify` 就是这种做法）。几十到几百条的服务规则继续逐条深度验证。
2. **增量审计加轮换复查**：记录每个条目上次检查的时间和结果。新增、改动过的条目当周检查，其余每周查四分之一，每个条目四周至少复查一次。删除要求间隔一周的两次检查都确认不存在，比现在更稳。每周工作量约等于「新条目数 + 总条目数 / 4」。
3. **按服务分片并行（matrix）**：DNS 检查和官方网页读取按服务分到多个任务。仓库是公开的，Actions 不限分钟数，最多同时 20 个任务。多来源对比和单一来源验证要跨规则去重，仍在一个任务里汇总；多来源对比要先改成按后缀建索引（现在是逐个规则比对）。
4. **PR 分组**：每周 PR 只列需要决定的条目，按服务分组折叠；条目太多时按分类拆成几个 PR。

按这个方案估算，20 万条、8 个分片：DNS 每周约 5 万次检查，每片 5～10 分钟，主审计约 10～20 分钟。

### 地区兜底规则（cn / intl）

国内域名 `cn`（约 11 万条）和海外域名 `intl`（约 2.6 万条）按上面「分层」的做法处理：以上游为准，每周由 `scripts/update_region.py` 同步到 `data/region/`，不逐条验证，也不参与其他规则的多来源对比。

- **来源**：`cn` = [felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list) 的 `accelerated-domains.china.conf`（权威 DNS 在中国大陆的域名）+ v2fly `geolocation-cn`（去掉 `@!cn`）；`intl` = v2fly `geolocation-!cn`（去掉 `@cn`）+ [GFWList](https://github.com/gfwlist/gfwlist)。不用 Loyalsoldier、MetaCubeX 等二次合成的版本；blackmatrix7 的 ChinaMax / Global 只做交叉核对（它们比我们多出的条目大多是已失效的随机域名或旧的 GFWList 条目），结果列在运行摘要里。
- **冲突**：GFWList 收录的域名（含子域名）一律从 `cn` 去掉；两边都有的同一个域名，felixonmars 收录的留在 `cn`，其余留在 `intl`。一边的后缀下有另一边的子域名时不处理，靠推荐顺序（`intl` 在 `cn` 前）解决。
- **顶级域名**：不收整个 `.cn`、`.中国`、`.公司` 等通用后缀（部分外国网站的 `.cn` 域名被墙）；只收公司专用的品牌顶级域名，手写在 `data/services/cn.txt`。
- **排除**：在 `ignore.txt` 写 `cn,<域名>` 或 `intl,<域名>`，该域名及其子域名不再收录。
- **保护**：任一上游取不到、或条数异常少时，本周不更新；某个列表比上次少了 10% 以上时不更新该列表。这两种情况都会在审计 PR 里报警。
- **抽样**：每周各抽 300 条查 DNS（`cn` 用阿里 / DNSPod，`intl` 用 Cloudflare / Google），不存在的比例超过 10% 时报警（2026-12 实测 `cn` 约 1%、`intl` 约 5%，后者主要是 GFWList 里已失效的旧域名）。
- **格式**：只输出纯域名格式。mihomo 的 `.mrs` 由 `scripts/mrs.py` 调用固定版本的 mihomo（workflow 里的 `MIHOMO_VERSION`）转换，CI 会确认它与文本规则一致；升级 mihomo 版本后要重新生成并提交 `.mrs`。
- **耗时**：CI 实测同步加抽样共约 2.5 分钟。

### 国内交叉确认

GitHub 的服务器在国外，只在国内解析的域名（国内广告平台、按地区解析的域名）用海外解析器查会得到 NXDOMAIN。所以海外两个解析器都说不存在时，再用阿里 DNS（`dns.alidns.com`）和腾讯 DNSPod（`doh.pub`）查一次：

- 国内也返回 NXDOMAIN：确认失效，删除。
- 国内能解析：保留，不报告。
- 国内给出了 IP，但对同一域名下随机生成的、肯定不存在的名字（如 `audit-1a2b3c4d.facebook.com`）也给出 IP：说明国内的应答是 DNS 污染或泛解析，不可信，以海外结果为准。被墙的服务（Facebook 等）属于这种情况。
- 国内解析器都无响应：不删，在报告里注明。

PR 上有你的手动提交时，下周的审计不会覆盖它；合并或关闭后才会生成新的审计 PR。

> 第一次使用需要在仓库 **Settings → Actions → General → Workflow permissions** 勾选「Allow GitHub Actions to create and approve pull requests」，否则任务只能推送分支、无法开 PR。

## 本地运行

```bash
python3 scripts/audit.py                         # 全部检查，报告输出到终端
python3 scripts/audit.py --only netflix,spotify  # 只查指定规则（逗号分隔，也可重复 --only）
python3 scripts/audit.py --no-dns                # 跳过 DNS 检查
python3 scripts/audit.py --apply && python3 scripts/build.py   # 写回源文件并重新生成
```

本地运行时设置 `GH_TOKEN`（如 `GH_TOKEN=$(gh auth token)`）可以避免 `api.github.com` 被限流；CI 里已自动设置。

也可以在 Actions 页面手动运行 build 工作流，勾选 `dry_run` 只看报告、不开 PR；`only` 填规则名（逗号分隔，如 `netflix,spotify`）只审计这些规则，忽略清单复查也只查它们的条目，适合新增规则后快速验证（`only` 必须同时勾选 `dry_run`）。试运行时完整报告除了写进运行摘要，也会打印到日志里（日志可以用 API 下载）。

## 抓包补充

最准确的来源是 App 实际发出的请求。上游列表和官方网页都可能漏掉的域名（比如第三方 CDN 上的专用主机名），只能从请求日志里找。

**导出日志：**

- **mihomo**：把 `log-level` 设为 `info`（或在 Clash Verge / FlClash 等客户端的「日志」页面），打开目标 App 正常使用几分钟（登录、播放、搜索、切换页面），然后复制或导出日志。日志里每条连接形如 `[TCP] 192.168.1.5:50123(Netflix) --> api.netflix.com:443 match ...`。
- **Surge**：Mac 上打开 Dashboard（或 iOS 上的「最近请求」），筛选目标 App 的请求，全选后复制或导出。

**处理日志：**

```bash
python3 scripts/import_log.py mihomo.log --grep Netflix
```

脚本从日志中提取所有域名，去掉已被任何规则覆盖的，按可注册域名分组列出剩下的，并统计出现次数。`--grep` 只处理包含指定文字（App 名、进程名、策略组名）的行，`--covered` 同时列出已覆盖的域名和所属规则。

也可以直接把日志文件发到项目对话里，由 Claude 运行脚本、核对后提 PR。日志可能包含你访问过的其他网站和局域网 IP，发送前可以先用 `--grep` 只保留目标 App 的行。
