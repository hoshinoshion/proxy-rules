<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Discord

Discord 网页、客户端、API、Gateway、CDN、语音服务器与 Activities

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://discord.com |
| 探索时间 | 2026-12-09 |
| 源文件 | [`data/services/discord.txt`](../../../data/services/discord.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 26 |
| IP-CIDR | 1 |
| PROCESS-NAME | 5 |
| **合计** | **35** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [discord.yaml](./discord.yaml) | classical | 35 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discord/discord.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/discord/discord.yaml) |
| [discord_domain.txt](./discord_domain.txt) | domain | 29 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discord/discord_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/discord/discord_domain.txt) |
| [discord_ipcidr.txt](./discord_ipcidr.txt) | ipcidr | 1 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discord/discord_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/discord/discord_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  discord:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discord/discord.yaml
    path: ./rules/discord.yaml
    interval: 86400

rules:
  - RULE-SET,discord,Discord
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  discord-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discord/discord_domain.txt
    path: ./rules/discord_domain.txt
    interval: 86400
  discord-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/discord/discord_ipcidr.txt
    path: ./rules/discord_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,discord-domain,Discord
  - RULE-SET,discord-ipcidr,Discord,no-resolve
```

- 示例里的 `Discord` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 语音 / 视频通话走 UDP，连的是 Discord 自有的 `66.22.192.0/18` 网段（RIPE 登记在 Discord Inc. 名下，由 i3D.net 等托管商代为宣告，所以没有 Discord 自己的 ASN 可用）。**语音要稳定，请用带 IP 的规则**，并确认代理节点支持 UDP。
- Discord 的网页和 API 在 Cloudflare 上、部分语音节点在 Google Cloud 上，这些 IP 是多家网站共用的，没有收录，只能靠域名匹配。
- 收录了 Discord 自己做的小游戏 / 机器人站点（`airhornbot.com`、`watchanimeattheoffice.com` 等）和附件上传用的 Google Cloud Storage 存储桶主机名。
- 附件上传主机 `discord-attachments-uploads-prd.storage.googleapis.com`和 `discordapp.page.link` 也被 [Google](../google/) 规则覆盖，两者指向不同节点时，把本规则写在 Google 前面。

## 数据来源

- 官方：[discord/discord-api-docs](https://github.com/discord/discord-api-docs/blob/main/developers/reference.mdx)（API、CDN、Gateway 主机名）；IP 段：[RIPE 登记信息](https://rdap.db.ripe.net/ip/66.22.192.0/18)（US-DISCORD1，Discord Inc.）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/discord)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Discord)
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Discord.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Discord%2C%20Inc..json)
- 官方网页版：[discord.com/login](https://discord.com/login)
