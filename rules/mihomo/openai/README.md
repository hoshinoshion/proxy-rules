<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# OpenAI

ChatGPT（网页版、App、桌面版、语音、Atlas 浏览器的 ChatGPT 功能）、Codex、Sora、OpenAI API 与开发者平台、Prism，以及 OpenAI 自有的 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://openai.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| ASN | AS401518 |
| 源文件 | [`data/services/openai.txt`](../../../data/services/openai.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 7 |
| DOMAIN-SUFFIX | 13 |
| DOMAIN-KEYWORD | 1 |
| IP-CIDR | 4 |
| PROCESS-NAME | 8 |
| **合计** | **33** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [openai.yaml](./openai.yaml) | classical | 33 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openai/openai.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/openai/openai.yaml) |
| [openai_domain.txt](./openai_domain.txt) | domain | 20 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openai/openai_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/openai/openai_domain.txt) |
| [openai_ipcidr.txt](./openai_ipcidr.txt) | ipcidr | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openai/openai_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/openai/openai_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  openai:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openai/openai.yaml
    path: ./rules/openai.yaml
    interval: 86400

rules:
  - RULE-SET,openai,OpenAI
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  openai-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openai/openai_domain.txt
    path: ./rules/openai_domain.txt
    interval: 86400
  openai-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openai/openai_ipcidr.txt
    path: ./rules/openai_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,openai-domain,OpenAI
  - RULE-SET,openai-ipcidr,OpenAI,no-resolve
```

- 示例里的 `OpenAI` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **请把本规则指向 OpenAI 支持的地区的节点**（中国大陆、香港等地不提供服务）：ChatGPT、Sora 和 OpenAI API 都按访问时的 IP 判断地区，不支持的地区会提示「unsupported_country_region_territory」或直接无法登录。网页、App 接口和静态资源最好走同一个节点，换出口 IP 容易触发 Cloudflare 人机验证。
- 不收第三方共用服务：ChatGPT 页面还会用到 Statsig（`featuregates.org`、`statsigapi.net`、`prodregistryv2.org`，OpenAI 2025 年收购，但仍是很多网站共用的服务）、Intercom（客服）、Stripe（付款）、Sentry / Datadog（错误统计）、Cloudflare 人机验证（`challenges.cloudflare.com`）和 LiveKit 的共用服务器（`host.livekit.cloud`、`turn.livekit.cloud`）。它们在中国大陆一般能直连，不影响使用；遇到登录验证一直转圈、语音连不上时，可以让这些域名也走代理。只有 OpenAI 专用的主机（`openai-api.arkoselabs.com`、`chatgpt.livekit.cloud`、OpenAI 在 Azure / imgix 上的存储和 CDN 主机）收在本规则里。
- IP 规则 = OpenAI 自己的 AS401518（`199.47.142.0/23` 等），只有 OpenAI 自己用，不含云客户。ChatGPT 和 API 的大部分入口在 Cloudflare 上，这些 IP 是多家网站共用的，没有收录，只靠域名匹配。
- 进程规则只收 ChatGPT / Codex 桌面版和命令行（`codex`）、ChatGPT / Sora 安卓版，**不收 ChatGPT Atlas 浏览器**：浏览器的全部网页流量都会被它带走。Atlas 里的 ChatGPT 功能走 `chatgpt.com`，靠域名匹配就够了。
- 不收 `ai.com`：它 2026 年 2 月已被 Crypto.com 创始人买下，现在是另一家公司的 AI 智能体平台，不再跳转到 ChatGPT。

## 数据来源

- 官方：OpenAI 帮助中心 [ChatGPT 网络设置建议](https://help.openai.com/en/articles/9247338-network-recommendations-for-chatgpt-errors-on-web-and-apps)（需要放行的域名）
- 官方开源客户端：[openai/codex](https://github.com/openai/codex/blob/main/codex-rs/login/src/server.rs)（Codex 登录用的 `auth.openai.com`）、[openai/openai-python](https://github.com/openai/openai-python)（`api.openai.com`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/openai)（不收其中的第三方统计 / 问卷主机）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/OpenAI)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/OpenAi.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)、[VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/openai.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对；不收其中的 Statsig、Intercom、Stripe、Sentry、Auth0 等共用服务和 DigitalOcean 共用 IP）
- ASN 前缀：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS401518，登记为 OpenAI OpCo LLC）
- 官方网页版：[chatgpt.com](https://chatgpt.com/)（每周审计读取网页及其脚本里引用的域名）
