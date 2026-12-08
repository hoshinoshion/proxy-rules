# proxy-rules

多代理工具分流规则。每个服务只维护**一份**与工具无关的源文件，由脚本编译成各工具的规则文件和说明文档，保证不同工具间的规则一致。

## 规则列表

- [**mihomo (Clash Meta)**](rules/mihomo/)：classical / domain / ipcidr 规则集
- [**Surge**](rules/surge/)：RULE-SET

目前有：

- **广告**：精简广告拦截（配合 `REJECT` 使用）
- **流媒体**：Netflix
- **音乐**：Spotify
- **社交**：Meta（合集）、Facebook、Messenger、Instagram、WhatsApp、Threads、Meta AI、Quest
- **游戏**：蔚蓝档案 日服、蔚蓝档案 国际服

完整列表按分类列在上面两个总览页里。

每个规则目录里都有说明文档，列出规则统计、订阅链接（GitHub / jsDelivr）、配置示例和注意事项。

## 目录结构

```
data/
  services/<规则>.txt      # 规则源文件（人工维护）
  asn/AS<号>.txt           # ASN 前缀缓存（脚本生成，勿手改）
  audit/upstreams.json     # 每个规则对应的上游来源、证书透明日志查询
  audit/ignore.txt         # 审计时不再提议的域名
scripts/
  update_asn.py            # 从 ipverse/as-ip-blocks 刷新 ASN 前缀
  build.py                 # 源文件 → rules/；--check 用于 CI 校验
  audit.py                 # 多来源对比、证书透明日志、DNS 存活检查
  sources.py               # 上游规则下载与解析（audit.py 使用）
  import_log.py            # 从 Surge / mihomo 请求日志中找出未覆盖的域名
reports/audit.md           # 最近一次审计报告（自动生成）
docs/audit.md              # 审计方法、数据来源、抓包补充说明
rules/                     # 生成产物（勿手改）
  <工具>/README.md         # 该工具的规则总览，按分类列出
  <工具>/<规则>/README.md  # 单个规则的说明
  mihomo/<规则>/<规则>.yaml、<规则>_domain.txt、<规则>_ipcidr.txt
  surge/<规则>/<规则>.list
```

## 源文件格式

`data/services/<规则>.txt`，文件名即规则 ID（目录名、文件名都用它）。`#` 之后为注释。

**元数据**（`@键: 值`，用于生成说明文档）：

| 键 | 含义 |
| --- | --- |
| `@name` | 显示名（必填），也是配置示例里的策略组名 |
| `@category` | 分类，总览页按它分组 |
| `@desc` | 一句话说明 |
| `@url` | 官网 |
| `@policy` | 配置示例里使用的策略（如 `REJECT`），默认用 `@name` 作策略组名 |
| `@note` | 注意事项，可写多行 |
| `@source` | 数据来源，可写多行 |

**规则**（`<类型>,<值>`）：

| 类型 | 含义 | mihomo | Surge |
| --- | --- | --- | --- |
| `domain` | 完整域名 | `DOMAIN` / `example.com` | `DOMAIN` |
| `suffix` | 域名及其子域 | `DOMAIN-SUFFIX` / `+.example.com` | `DOMAIN-SUFFIX` |
| `keyword` | 域名关键词 | `DOMAIN-KEYWORD`（仅 classical） | `DOMAIN-KEYWORD` |
| `ip-cidr` | IPv4 / IPv6 网段 | `IP-CIDR(6),…,no-resolve` | `IP-CIDR(6),…,no-resolve` |
| `asn` | 自治系统号，构建时展开为网段 | 同上 | 同上 |
| `process` | 进程名 / Android 包名 | `PROCESS-NAME` | `PROCESS-NAME`（仅 macOS） |
| `include` | 引入另一个规则的全部内容，用于做合集 | — | — |

`build.py` 会检查未知类型、重复条目、被某个 `suffix` 覆盖的冗余条目，以及 `include` 循环；合集展开后自动去重。

## 维护流程

- **新增规则**：新建 `data/services/<规则>.txt`，运行 `python3 scripts/update_asn.py && python3 scripts/build.py`，提交源文件和 `rules/`。
- **选数据源**：新增或复查规则时，针对该服务**广泛寻找最合适的数据源**，不局限于项目已经用过的来源：服务的官方文档（网络 / 防火墙要求、ISP 说明）、公司域名归属数据、专门维护该服务或游戏的社区列表和工具（抓包记录、资源下载器、私服的转发列表）等。合适的来源加进 [`data/audit/upstreams.json`](data/audit/upstreams.json) 参与每周审计，并在规则源文件的 `@source` 里写明（会出现在规则的 README 中）。做法见 [docs/audit.md#选择数据源](docs/audit.md#选择数据源)。
- **做合集**：在合集源文件里写 `include,<规则>`，如 [`meta.txt`](data/services/meta.txt)。
- **新增工具**：在 `scripts/build.py` 中写一个 `Target` 子类并加入 `TARGETS`。
- **自动审计**：GitHub Actions 每周一刷新 ASN 前缀，并做多来源对比、证书透明日志发现和 DNS 存活检查，有变化就开 PR（分支 `auto/weekly-audit`）等你审核，不会自动合并。详见 [docs/audit.md](docs/audit.md)。
- **抓包补充**：用 `scripts/import_log.py` 从 Surge / mihomo 的请求日志里找出还没被规则覆盖的域名，见 [docs/audit.md#抓包补充](docs/audit.md#抓包补充)。
- 每次推送 / PR 会运行 `build.py --check`，确保 `rules/` 与源文件一致。

## 数据来源

- 域名：[v2fly/domain-list-community](https://github.com/v2fly/domain-list-community)、[MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)、[SukkaW/Surge](https://github.com/SukkaW/Surge)，多来源交叉对比、人工核对后整理
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar)（按公司整理的自有域名）
- 各服务的官方文档、专门的社区列表与工具：写在每个规则的 README「数据来源」里
- 广告规则核对：[StevenBlack/hosts](https://github.com/StevenBlack/hosts)、[anti-AD](https://github.com/privacy-protection-tools/anti-AD)、[AdGuard DNS filter](https://github.com/AdguardTeam/AdGuardSDNSFilter)、[Loyalsoldier/clash-rules](https://github.com/Loyalsoldier/clash-rules)
- 新域名发现：[crt.sh](https://crt.sh) 证书透明日志、用户提供的请求日志
- 域名存活：Cloudflare / Google DNS-over-HTTPS
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)

各来源的用法和取舍规则见 [docs/audit.md](docs/audit.md)。
