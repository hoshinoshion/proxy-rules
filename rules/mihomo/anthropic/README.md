<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Anthropic

Claude（网页版、桌面版、App、Claude Code、Cowork、Artifacts 与 MCP 应用）、Claude API 与开发者平台、Anthropic 官网，以及 Anthropic 自有的 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://www.anthropic.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| ASN | AS399358 |
| 源文件 | [`data/services/anthropic.txt`](../../../data/services/anthropic.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 18 |
| IP-CIDR | 2 |
| IP-CIDR6 | 2 |
| PROCESS-NAME | 5 |
| **合计** | **29** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [anthropic.yaml](./anthropic.yaml) | classical | 29 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anthropic/anthropic.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/anthropic/anthropic.yaml) |
| [anthropic_domain.txt](./anthropic_domain.txt) | domain | 20 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anthropic/anthropic_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/anthropic/anthropic_domain.txt) |
| [anthropic_ipcidr.txt](./anthropic_ipcidr.txt) | ipcidr | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anthropic/anthropic_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/anthropic/anthropic_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  anthropic:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anthropic/anthropic.yaml
    path: ./rules/anthropic.yaml
    interval: 86400

rules:
  - RULE-SET,anthropic,Anthropic
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  anthropic-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anthropic/anthropic_domain.txt
    path: ./rules/anthropic_domain.txt
    interval: 86400
  anthropic-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/anthropic/anthropic_ipcidr.txt
    path: ./rules/anthropic_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,anthropic-domain,Anthropic
  - RULE-SET,anthropic-ipcidr,Anthropic,no-resolve
```

- 示例里的 `Anthropic` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **请把本规则指向 Claude 支持的地区的节点**（中国大陆、香港等地不提供服务）：Claude 和 Claude API 按访问时的 IP 判断地区，不支持的地区会提示「App unavailable」或 API 返回 `403`。网页和接口最好走同一个节点。
- IP 规则 = Anthropic 官方公布的 [入站 IP](https://platform.claude.com/docs/en/api/ip-addresses)（`160.79.104.0/23`、`153.61.224.0/22`、`2607:6bc0::/48`，`api.anthropic.com` 直接解析到这里）+ Anthropic 自己的 AS399358，只有 Anthropic 自己用。官方页面每周审计对比，出现新网段会在审计 PR 里提示。claude.ai 等网页在 Cloudflare 上，只靠域名匹配。用 Google Cloud 上的 Claude（`claude.googleapis.com`）或 AWS 上的 Claude Platform 时，请求发往云厂商的入口，不经过这些 IP。
- 不收第三方共用服务：Claude 页面和 Claude Code 还会用到 Sentry / Datadog（错误统计）、hCaptcha 与 Cloudflare 人机验证、Intercom（客服）、`storage.googleapis.com`（旧版 Claude Code 安装包、插件统计）、`registry.npmjs.org`（npm 安装）。它们在中国大陆一般能直连；`storage.googleapis.com` 在 [Google](../google/) 规则里。也不收 Model Context Protocol 的网站（`modelcontextprotocol.io` 等）：MCP 已在 2025 年交给 Linux 基金会管理，是开源项目官网。
- 进程规则收 Claude 桌面版、Claude Code 命令行（`claude`）和安卓版。**用进程规则时 Claude Code 的全部流量都会走本规则**，包括它调用的 MCP 服务、`git`、网页抓取等。

## 数据来源

- 官方：[Claude Code 网络配置](https://code.claude.com/docs/en/network-config)（需要放行的主机名）、[Claude 桌面版网络与遥测](https://claude.com/docs/third-party/claude-desktop/telemetry)、[Claude for Science 网络要求](https://claude.com/docs/claude-science/network-requirements)、[API IP 地址](https://platform.claude.com/docs/en/api/ip-addresses)（入站 IP）
- 官方开源客户端：[anthropics/anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python/blob/main/src/anthropic/_client.py)（`api.anthropic.com`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/anthropic)（不收其中的第三方统计主机）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Claude)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Claude.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)、[VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/anthropic.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对；不收其中的共用服务）
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS399358，登记为 Anthropic PBC）
- 官方网页版：[claude.ai](https://claude.ai/login)（每周审计读取网页及其脚本里引用的域名）
