# proxy-rules

多代理工具分流规则。每个服务只维护**一份**与工具无关的源文件，由脚本编译成各工具的规则格式，保证不同工具间规则一致。

目前支持：

| 服务 | mihomo (Clash Meta) | Surge |
| --- | --- | --- |
| Netflix | classical / domain / ipcidr | RULE-SET / DOMAIN-SET |
| Spotify | classical / domain | RULE-SET / DOMAIN-SET |

## 目录结构

```
data/
  services/<服务>.txt     # 规则源文件（人工维护）
  asn/AS<号>.txt          # ASN 前缀缓存（脚本生成，勿手改）
scripts/
  update_asn.py           # 从 ipverse/as-ip-blocks 刷新 ASN 前缀
  build.py                # 源文件 → rules/；--check 用于 CI 校验
rules/                    # 生成产物，供客户端直接引用（勿手改）
  mihomo/classical/<服务>.yaml   # behavior: classical，含全部规则类型
  mihomo/domain/<服务>.txt       # behavior: domain，仅域名
  mihomo/ipcidr/<服务>.txt       # behavior: ipcidr，仅 IP
  surge/ruleset/<服务>.list      # RULE-SET，含全部规则类型
  surge/domainset/<服务>.txt     # DOMAIN-SET，仅域名
```

## 使用

以下链接把 `<服务>` 换成 `netflix` 或 `spotify`。也可用 jsDelivr 加速：`https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/...`

### mihomo

最简单：一个 classical 规则集就够（包含关键词、IP、进程规则）。

```yaml
rule-providers:
  netflix:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/classical/netflix.yaml
    path: ./rules/netflix.yaml
    interval: 86400
  spotify:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/classical/spotify.yaml
    path: ./rules/spotify.yaml
    interval: 86400

rules:
  - RULE-SET,netflix,Netflix
  - RULE-SET,spotify,Spotify
```

追求匹配性能时可改用 `domain` + `ipcidr` 两个规则集（`format: text`）。注意 domain 行为不支持关键词，会少掉 `DOMAIN-KEYWORD` 规则（Netflix 的 AWS API 入口、Spotify 的关键词兜底）。

```yaml
rule-providers:
  netflix-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/domain/netflix.txt
    path: ./rules/netflix-domain.txt
    interval: 86400
  netflix-ip:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ipcidr/netflix.txt
    path: ./rules/netflix-ip.txt
    interval: 86400

rules:
  - RULE-SET,netflix-domain,Netflix
  - RULE-SET,netflix-ip,Netflix,no-resolve
```

### Surge

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/ruleset/netflix.list,Netflix
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/ruleset/spotify.list,Spotify
```

`surge/domainset/` 下的 DOMAIN-SET 只含域名，可与 RULE-SET 搭配使用以提升大列表的匹配速度。

## 源文件格式

`data/services/<服务>.txt`，第一行注释是服务显示名，每行 `<类型>,<值>`，`#` 之后为注释：

| 类型 | 含义 | mihomo | Surge |
| --- | --- | --- | --- |
| `domain` | 完整域名 | `DOMAIN` / `example.com` | `DOMAIN` / `example.com` |
| `suffix` | 域名及其子域 | `DOMAIN-SUFFIX` / `+.example.com` | `DOMAIN-SUFFIX` / `.example.com` |
| `keyword` | 域名关键词 | `DOMAIN-KEYWORD`（仅 classical） | `DOMAIN-KEYWORD`（仅 RULE-SET） |
| `ip-cidr` | IPv4 / IPv6 网段 | `IP-CIDR(6),…,no-resolve` | `IP-CIDR(6),…,no-resolve` |
| `asn` | 自治系统号，构建时展开为网段 | 同上 | 同上 |
| `process` | 进程名 / Android 包名 | `PROCESS-NAME` | `PROCESS-NAME`（仅 macOS） |

`build.py` 会检查未知类型、重复条目，以及已被某个 `suffix` 覆盖的冗余条目。

## 维护流程

- **新增服务**：新建 `data/services/<服务>.txt`，运行 `python3 scripts/update_asn.py && python3 scripts/build.py`，提交源文件和 `rules/`。
- **新增工具**：在 `scripts/build.py` 中写一个 `render_<工具>()` 并加入 `TARGETS`。
- **自动更新**：GitHub Actions 每周一刷新 ASN 前缀并重新生成规则；每次推送 / PR 会运行 `build.py --check`，确保 `rules/` 与源文件一致。

## 数据来源

- 域名：[v2fly/domain-list-community](https://github.com/v2fly/domain-list-community)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)，人工核对后整理
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)
