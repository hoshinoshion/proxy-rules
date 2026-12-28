# proxy-rules

多代理工具分流规则。每个服务只维护**一份**与工具无关的源文件，由脚本编译成各工具的规则文件和说明文档，保证不同工具间的规则一致。

**网站：<https://rules.hoshinoshion.org>**，可以浏览全部规则、查询域名、复制订阅链接，或选好规则后生成整段配置。

## 规则列表

- [**mihomo (Clash Meta)**](rules/mihomo/)：classical / domain / ipcidr 规则集
- [**Surge**](rules/surge/)：RULE-SET

覆盖广告、流媒体、直播、音乐、社交、AI、游戏、网盘、下载、新闻、金融、通信、网络工具、地区等分类，大部分服务按产品细分，同时提供合集（如 Meta、Google、Apple、Microsoft，以及国内流媒体、海外流媒体）。完整列表、规则数和探索时间见上面两个总览页。

每个规则目录里都有说明文档，列出规则统计、订阅链接（GitHub / jsDelivr）、配置示例、注意事项和数据来源。说明里的几个字段：

- **探索时间**：最近一次人工探索该规则（新增规则，或重新查找数据源、补查新产品与新域名）的日期。每周自动审计的改动和按审计报告做的零星增删不算，不会更新它；时间久了可以考虑重新探索。
- **官方网页版**（「数据来源」里）：每周审计会读取的官方网页，从网页及其脚本里找出引用的新域名。

## 快速开始

订阅链接的格式是固定的，把 `<规则>` 换成规则 ID（即目录名，如 `netflix`、`meta`、`blue-archive-jp`）：

| 工具 | GitHub | jsDelivr（国内网络更稳定，有缓存延迟） |
| --- | --- | --- |
| mihomo | `https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/<规则>/<规则>.yaml` | `https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/<规则>/<规则>.yaml` |
| Surge | `https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/<规则>/<规则>.list` | `https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/<规则>/<规则>.list` |

**mihomo** 示例（局域网直连 + 广告拦截 + Netflix + Meta，Instagram 单独走另一个策略组）：

```yaml
rule-providers:
  lan:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lan/lan.yaml
    path: ./rules/lan.yaml
    interval: 86400
  ads:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ads/ads.yaml
    path: ./rules/ads.yaml
    interval: 86400
  netflix:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/netflix/netflix.yaml
    path: ./rules/netflix.yaml
    interval: 86400
  instagram:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/instagram/instagram.yaml
    path: ./rules/instagram.yaml
    interval: 86400
  meta:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/meta/meta.yaml
    path: ./rules/meta.yaml
    interval: 86400

rules:
  - RULE-SET,lan,DIRECT          # 局域网放最前面
  - RULE-SET,ads,REJECT          # 其次是广告
  - RULE-SET,netflix,Netflix
  - RULE-SET,instagram,Instagram # 细分规则写在合集之前
  - RULE-SET,meta,Meta
  # ……其他规则
  - MATCH,PROXY
```

**Surge** 示例：

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/lan/lan.list,DIRECT
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/ads/ads.list,REJECT
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/netflix/netflix.list,Netflix
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/instagram/instagram.list,Instagram
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/meta/meta.list,Meta
# ……其他规则
FINAL,PROXY
```

要点：

- `Netflix`、`Meta` 等是策略组名，换成你配置里实际的策略组。
- 规则从上到下匹配，先匹配先生效：**局域网规则（直连）放最前面，其次是广告规则**；细分规则（Instagram、WhatsApp 等）想走不同策略时写在合集（Meta）之前，否则只用合集即可。各合集的写法见下方「合集与细分规则」。
- mihomo 还提供只含域名 / 只含 IP 的规则集，匹配更快，用法见各规则目录的说明。
- 规则的变更都经过审核后才合并到 `main`，客户端按 `interval`（上例为一天）自动拉取。

也可以在[规则网站](https://rules.hoshinoshion.org)上浏览全部规则、复制订阅链接，或选好规则后生成整段配置，见下方「网站」。

## 合集与细分规则

合集包含其细分规则的全部内容（IP 段通常只在合集里），**所有产品走同一策略时只写合集**；想让某个产品走不同策略，就把它的细分规则写在合集**之前**。

| 合集 | 细分规则 | 常见写法 |
| --- | --- | --- |
| [国内流媒体](rules/mihomo/streaming-cn/) | 哔哩哔哩、爱奇艺、优酷、腾讯视频、芒果TV、斗鱼、虎牙等国内平台 | 只写合集并设为 `DIRECT`；在海外看国内限定内容时指向回国节点 |
| [海外流媒体](rules/mihomo/streaming-intl/) | Netflix、Disney+、BBC iPlayer、ABEMA 等所有需要代理的流媒体与直播平台 | 只写合集；限定地区的服务（如 BBC iPlayer、ABEMA）要走对应地区节点时，把它们的规则写在合集前面。同时用国内流媒体合集时，海外合集写在前面；同时用 Google、Apple 合集时，海外合集通常写在后面，YouTube、Apple TV 会跟着写在前面的合集走 |
| [Meta](rules/mihomo/meta/) | Facebook（含 Messenger）、Messenger、Instagram、WhatsApp、Threads、Meta AI（含 Muse）、Meta Quest | 只写 Meta；某个产品要单独走节点时把它写在 Meta 前面 |
| [Google](rules/mihomo/google/) | YouTube、Google AI | AI 服务常要指定地区：`Google AI` → `YouTube` → `Google`。YouTube、Google AI 离不开 Google 的共用域名（登录、`gstatic.com` 等），所以 Google 合集本身也要走代理 |
| [GitHub](rules/mihomo/github/) | GitHub Copilot | `GitHub Copilot` → `GitHub`；Copilot 也要用 GitHub 的登录和 `api.github.com`，GitHub 本身同样要能连通 |
| [Apple](rules/mihomo/apple/) | Apple Intelligence、Apple News、Apple TV、TestFlight、Apple Music、Apple Podcasts、App Store、iCloud、系统更新与下载、推送通知 | **反过来用**：需要代理的子规则写在前面，Apple 合集放在最后设为 `DIRECT`（Apple 在国内有 CDN，国区 iCloud 必须直连）。见下例 |
| [Microsoft](rules/mihomo/microsoft/) | 微软中国、Windows 更新与微软下载、Microsoft Copilot、必应、Microsoft 365、OneDrive、Xbox | **和 Apple 一样反过来用**，合集放最后设为 `DIRECT`。子规则之间有重叠，顺序见下例。不包含 GitHub、LinkedIn、Minecraft 等子公司的服务 |

Apple 的推荐写法（mihomo，Surge 同理；策略组按你的 Apple 账号地区选节点）：

```yaml
rules:
  - RULE-SET,apple-intelligence,Apple Intelligence  # 外区设备 / 账号用，节点和账号同地区
  - RULE-SET,apple-news,Apple News                  # 只开放美英加澳
  - RULE-SET,apple-tv,Apple TV
  - RULE-SET,testflight,PROXY
  # 用外区账号且直连加载慢时再加：apple-music、apple-podcasts、app-store
  - RULE-SET,apple,DIRECT                           # 合集最后，其余 Apple 服务（含 iCloud、系统更新、推送）直连
```

微软的推荐写法（mihomo，Surge 同理）：

```yaml
rules:
  - RULE-SET,microsoft-cn,DIRECT          # 必应国内版、世纪互联：先于必应国际版
  - RULE-SET,windows-update,DIRECT        # 系统更新、游戏与 Office 下载：先于 Xbox、Microsoft 365
  - RULE-SET,microsoft-copilot,Copilot    # 大陆不提供，走代理
  - RULE-SET,bing,PROXY                   # 想用必应国际版时
  # 直连不稳定时再加：microsoft-365、onedrive、xbox（Xbox 云游戏必须走代理）
  - RULE-SET,microsoft,DIRECT             # 合集最后，其余微软服务直连
```

另外，**xAI 要写在 X（Twitter）之前**：`grok.x.com` 收在 xAI 规则里，X 规则的 `x.com` 会覆盖它。X 网页和 App 里的 Grok 走 `x.com` 的接口，跟着 X 规则走。

**游戏平台的下载规则要写在平台规则之前**：Steam、PlayStation、Epic Games 的游戏下载在国内有 CDN 节点，单独拆成直连规则（任天堂、Rockstar Games 没有国内下载节点，不拆）：

```yaml
rules:
  - RULE-SET,steam-download,DIRECT         # 游戏下载与客户端更新：先于 Steam
  - RULE-SET,steam-china,DIRECT            # 蒸汽平台、CS2 / Dota 2 国服
  - RULE-SET,steam,Steam                   # 商店、社区（社区常要代理）
  - RULE-SET,playstation-download,DIRECT   # 游戏与系统更新下载：先于 PlayStation
  - RULE-SET,playstation,PlayStation
  - RULE-SET,epic-games-download,DIRECT     # 游戏下载：先于 Epic Games
  - RULE-SET,epic-games,Epic Games
  - RULE-SET,nintendo,Nintendo
```

**地区兜底规则放在最后**：[海外域名 `intl`](rules/mihomo/intl/)（约 2.6 万条）和[国内域名 `cn`](rules/mihomo/cn/)（约 11 万条）用来兜住没有单独规则的网站，写在所有服务规则之后、`GEOIP,CN` 之前，`intl` 在 `cn` 之前。它们只提供纯域名格式（mihomo 的 `domain` / `mrs`、Surge 的 `DOMAIN-SET`），十几万条也不影响匹配速度：

```yaml
rule-providers:
  intl: {type: http, behavior: domain, format: mrs, url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/intl/intl.mrs, path: ./rules/intl.mrs, interval: 86400}
  cn:   {type: http, behavior: domain, format: mrs, url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cn/cn.mrs, path: ./rules/cn.mrs, interval: 86400}

rules:
  # ……广告、各服务规则
  - RULE-SET,intl,PROXY       # 先海外：cn 后缀下被墙的子域名在 intl 里
  - RULE-SET,cn,DIRECT
  - GEOIP,CN,DIRECT
  - MATCH,PROXY
```

```ini
[Rule]
# ……广告、各服务规则
DOMAIN-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/intl/intl.txt,PROXY
DOMAIN-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/cn/cn.txt,DIRECT
GEOIP,CN,DIRECT
FINAL,PROXY
```

各规则的说明里「注意事项」一节有更具体的建议。

## 目录结构

```
.github/workflows/build.yml  # CI 校验、每周审计与 ASN 刷新
.github/workflows/site.yml   # 网站的构建检查与部署
.github/pull_request_template.md  # PR 模板（含新增规则检查清单）
data/
  services/<规则>.txt      # 规则源文件（人工维护）
  asn/AS<号>.txt           # ASN 前缀缓存（脚本生成，勿手改）
  ip/<名>.txt              # 服务官方公布的 IP 列表缓存，如 Google（脚本生成，勿手改）
  region/<名>.txt          # 地区兜底规则 cn / intl 的域名列表（脚本生成，勿手改）
  audit/upstreams.json     # 每个规则对应的上游来源（含专门来源、官方网页版）与归属验证信息
  audit/ignore.txt         # 审计时不再提议的域名
scripts/
  update_asn.py            # 从 ipverse/as-ip-blocks 刷新 ASN 前缀，并刷新官方 IP 列表
  update_region.py         # 从上游同步地区兜底规则 cn / intl 的域名列表
  mrs.py                   # 调用 mihomo 把地区兜底规则和 @mrs 规则转换成 mrs（CI 校验用固定版本）
  build.py                 # 源文件 → rules/；--check 用于 CI 校验
  audit.py                 # 多来源对比、归属验证、DNS 存活检查
  sources.py               # 上游规则下载与解析（audit.py 使用）
  build_site.py            # 生成规则网站到 site/dist/（不提交）
  check_site.py            # 核对网站上的订阅文件与 rules/ 完全一致
  import_log.py            # 从 Surge / mihomo 请求日志中找出未覆盖的域名
site/
  src/                     # 网页的样式与脚本
  test/                    # 配置生成与排序检查的测试
  wrangler.jsonc           # Cloudflare Workers 配置
reports/audit.md           # 最近一次审计报告（自动生成）
docs/audit.md              # 审计方法、数据来源、抓包补充说明
rules/                     # 生成产物（勿手改）
  <工具>/README.md         # 该工具的规则总览，按分类列出
  <工具>/<规则>/README.md  # 单个规则的说明
  mihomo/<规则>/<规则>.yaml、<规则>_domain.txt、<规则>_ipcidr.txt（@mrs 规则另有 <规则>_domain.mrs、<规则>_ipcidr.mrs；地区兜底规则：<规则>.mrs、<规则>_domain.txt）
  surge/<规则>/<规则>.list（地区兜底规则：<规则>.txt，DOMAIN-SET）
```

## 源文件格式

`data/services/<规则>.txt`，文件名即规则 ID（目录名、文件名都用它）。`#` 之后为注释。

**元数据**（`@键: 值`，用于生成说明文档）：

| 键 | 含义 |
| --- | --- |
| `@name` | 显示名（必填） |
| `@group` | 配置示例和网站生成的配置里默认的策略组名，用英文。`@name` 本身是英文时不用写 |
| `@category` | 分类，总览页按它分组 |
| `@desc` | 一句话说明，显示在规则 README 开头 |
| `@summary` | 总览页用的简短说明（十几个字），不写时用 `@desc` |
| `@url` | 官网 |
| `@policy` | 配置示例里使用的策略（如 `REJECT`），不写时用策略组名（`@group` 或 `@name`） |
| `@explored` | 探索时间（必填，`YYYY-MM-DD`，北京时间），何时更新见下方「维护流程」 |
| `@mrs` | 写 `yes` 时 mihomo 额外提供 mrs 二进制格式（`<规则>_domain.mrs`，有 IP 时还有 `<规则>_ipcidr.mrs`）。只给条目上千的规则加，加上后不随条目数自动取消 |
| `@note` | 注意事项，可写多行 |
| `@source` | 数据来源，可写多行 |

有 `include` 的规则如果包含多个规则，或 `@desc` 里写了「合集」（如只包含 GitHub Copilot 的 GitHub），在总览页标为「合集」。合集设了 `@policy`（如 Apple 的 `DIRECT`）时，细分规则的说明会提示必须写在合集之前。

**规则**（`<类型>,<值>`）：

| 类型 | 含义 | mihomo | Surge |
| --- | --- | --- | --- |
| `domain` | 完整域名 | `DOMAIN` / `example.com` | `DOMAIN` |
| `suffix` | 域名及其子域 | `DOMAIN-SUFFIX` / `+.example.com` | `DOMAIN-SUFFIX` |
| `keyword` | 域名关键词 | `DOMAIN-KEYWORD`（仅 classical） | `DOMAIN-KEYWORD` |
| `ip-cidr` | IPv4 / IPv6 网段 | `IP-CIDR(6),…,no-resolve` | `IP-CIDR(6),…,no-resolve` |
| `asn` | 自治系统号，构建时展开为网段 | 同上 | 同上 |
| `ip-list` | 服务官方公布的 IP 列表（`data/ip/<名>.txt`，由 `update_asn.py` 按 `OFFICIAL_LISTS` 下载生成），构建时展开为网段 | 同上 | 同上 |
| `process` | 进程名 / Android 包名 | `PROCESS-NAME` | `PROCESS-NAME`（仅 macOS） |
| `include` | 引入另一个规则的全部内容，用于做合集 | — | — |
| `domain-list` | 引入 `data/region/<名>.txt` 生成的大型域名列表（由 `update_region.py` 同步）。含有它的规则只输出纯域名格式，不出 classical | `domain` / `mrs` | `DOMAIN-SET` |

`build.py` 会检查未知类型、重复条目、被某个 `suffix` 覆盖的冗余条目，以及 `include` 循环；合集展开后自动去重。

## 维护流程

- **新增规则**：新建 `data/services/<规则>.txt`，运行 `python3 scripts/update_asn.py && python3 scripts/build.py`，提交源文件和 `rules/`。逐项过一遍 [新增规则检查清单](docs/audit.md#新增规则检查清单)（PR 模板里也有）；规则没写进 `upstreams.json` 或没有 `@source` 时 CI 会报错。
- **探索时间**：新增规则时写上 `@explored: <当天日期>`；以后对某个规则**重新探索**之后改成当天日期，每周自动审计和零星增删不改（含义见上方「规则列表」）。缺少 `@explored` 或格式不对时 CI 会报错。
- **选数据源**：新增或复查规则时，针对该服务**广泛寻找最合适的数据源**，不局限于项目已经用过的来源：服务的官方文档（网络 / 防火墙要求、ISP 说明）、公司域名归属数据、专门维护该服务或游戏的社区列表和工具（抓包记录、资源下载器、私服的转发列表）等。合适的来源加进 [`data/audit/upstreams.json`](data/audit/upstreams.json) 参与每周审计，并在规则源文件的 `@source` 里写明（会出现在规则的 README 中）。做法见 [docs/audit.md#选择数据源](docs/audit.md#选择数据源)。
- **做合集**：在合集源文件里写 `include,<规则>`，如 [`meta.txt`](data/services/meta.txt)。
- **新增工具**：在 `scripts/build.py` 中写一个 `Target` 子类并加入 `TARGETS`。
- **自动审计**：GitHub Actions 每周一 03:17（北京时间）刷新 ASN 前缀和官方 IP 列表，并做多来源对比（含各服务专门来源和官方网页版引用的域名）、单一来源归属验证和 DNS 存活检查，有变化就开 PR（分支 `auto/weekly-audit`）等你审核，不会自动合并。详见 [docs/audit.md](docs/audit.md)。
- **抓包补充**：用 `scripts/import_log.py` 从 Surge / mihomo 的请求日志里找出还没被规则覆盖的域名，见 [docs/audit.md#抓包补充](docs/audit.md#抓包补充)。
- 每次推送 / PR 会运行 `build.py --check`，确保 `rules/` 与源文件一致。

## 数据来源

- 域名：[v2fly/domain-list-community](https://github.com/v2fly/domain-list-community)、[MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)、[SukkaW/Surge](https://github.com/SukkaW/Surge)，多来源交叉对比、人工核对后整理
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar)（按公司整理的自有域名）
- 各服务的官方资料（如 Telegram 官方 IP 列表、Discord API 文档、特斯拉官方 SDK）、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry)、专门的社区列表与工具：写在每个规则的 README「数据来源」里
- 广告规则核对：[StevenBlack/hosts](https://github.com/StevenBlack/hosts)、[anti-AD](https://github.com/privacy-protection-tools/anti-AD)、[AdGuard DNS filter](https://github.com/AdguardTeam/AdGuardSDNSFilter)、[Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules)
- 新域名发现：各服务专门来源、官方网页版引用的域名、用户提供的请求日志（证书透明日志已停用，原因见 [docs/audit.md](docs/audit.md#为什么不用证书透明日志)）
- 归属验证：CNAME、ASN 网段、权威 DNS（NS）、站点证书、[RDAP](https://rdap.org) 注册信息
- 域名存活：Cloudflare / Google DNS-over-HTTPS，海外查不到时用阿里 DNS / 腾讯 DNSPod 的 DoH 交叉确认
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)

各来源的用法和取舍规则见 [docs/audit.md](docs/audit.md)。

## 网站

网站地址是 <https://rules.hoshinoshion.org>。它是纯静态页面，由 `scripts/build_site.py` 从 `data/services/` 和本文件的「合集与细分规则」一节生成，托管在 Cloudflare Workers，没有服务端代码。规则文件随网站一起发布，内容与 GitHub raw 相同：

| 工具 | 订阅链接 |
| --- | --- |
| mihomo | `https://rules.hoshinoshion.org/mihomo/<规则>.yaml`（其他格式把文件名换成规则目录里对应的文件名） |
| Surge | `https://rules.hoshinoshion.org/surge/<规则>.list`（`cn`、`intl` 为 `.txt`） |

**排序检查**：配置生成页的先后关系由构建脚本根据规则内容和包含关系计算，新增规则后自动更新。计算结果与规则说明不一致时，在 `build_site.py` 的 `ORDER_OVERRIDES` 里指定；两个合集只因为包含同一个规则而重叠时（如 Google 和海外流媒体都包含 YouTube），先后只是默认顺序，写反不算错误。构建日志中出现「互相覆盖」或「形成循环」的警告时也在这里处理。

**推荐配置**：配置生成页「推荐配置」载入的规则和策略写在 `build_site.py` 的 `RECOMMENDED`。

**文件数**：Cloudflare 免费版每次部署最多 20,000 个文件，超过 19,500 个时构建日志会给出警告。

**本地预览**：

```sh
python3 scripts/build_site.py
node --test site/test/*.test.mjs
cd site && npx wrangler dev        # 打开 http://localhost:8787
```

**部署**：两种方式选一种，都会在 `main` 更新后自动部署。先把网站代码合并到 `main`，再做下面的设置。

方式一：在 Cloudflare 后台关联本仓库（Workers 和 Pages → 创建 → 导入仓库），填写：

| 设置 | 值 |
| --- | --- |
| Worker 名称 | `proxy-rules`（与 `site/wrangler.jsonc` 里的 `name` 一致） |
| 生产分支 | `main` |
| 非生产分支构建 | 关闭 |
| 根目录 | `site` |
| 构建命令 | `python3 ../scripts/build_site.py` |
| 部署命令 | `npx wrangler deploy`（默认值） |
| 环境变量 | 不需要 |

目前使用这种方式。

方式二：由 GitHub Actions（`site.yml`）部署。

1. 在 Cloudflare 后台「我的个人资料 → API 令牌」用「编辑 Cloudflare Workers」模板创建令牌，并复制账户 ID。
2. 在本仓库 Settings → Secrets and variables → Actions 的 Secrets 里添加 `CLOUDFLARE_API_TOKEN` 和 `CLOUDFLARE_ACCOUNT_ID`，然后手动运行一次 `site`。
3. 可选：在同一页的 Variables 里添加 `SITE_URL`（如 `https://rules.example.com`），以后每次部署完会自动核对线上的全部订阅文件。

使用方式一时不要添加这两个 Secrets：没有它们时 `site.yml` 只构建和测试，不会重复部署。

部署成功后，在 Cloudflare 后台的 `proxy-rules` Worker → 设置 → 域和路由里添加自定义域名。
