<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# xAI

Grok 网页版与 App（grok.com）、Grok Imagine、Grokipedia、Grok Build（原 Cursor：编辑器 / Agents Window、终端版、Cursor CLI、Cloud Agents 与 Grok Bot 的云端电脑）、xAI API 与开发者控制台（api.x.ai、console.x.ai）、SpaceXAI 账号登录、xAI 官网与文档

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://x.ai |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/xai.txt`](../../../data/services/xai.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 5 |
| DOMAIN-SUFFIX | 11 |
| PROCESS-NAME | 5 |
| **合计** | **21** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [xai.yaml](./xai.yaml) | classical | 21 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xai/xai.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/xai/xai.yaml) |
| [xai_domain.txt](./xai_domain.txt) | domain | 16 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xai/xai_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/xai/xai_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  xai:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xai/xai.yaml
    path: ./rules/xai.yaml
    interval: 86400

rules:
  - RULE-SET,xai,xAI
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  xai-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xai/xai_domain.txt
    path: ./rules/xai_domain.txt
    interval: 86400

rules:
  - RULE-SET,xai-domain,xAI
```

- 示例里的 `xAI` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **请把本规则指向 Grok 支持的地区的节点**（中国大陆等地不提供服务）：Grok 和 xAI API 按访问时的 IP 判断地区。Grok Build（Cursor）按 `*.cursor.sh` 接口请求的 IP 判断地区，在中国大陆、香港等地调用 OpenAI、Anthropic、Google 的模型会提示「Model not available in your region」。
- **和 X 的边界**：X 网页版和 X App 里的 Grok 走的是 `x.com` 上的接口，在 [X（Twitter）](../x/) 规则里，没法拆开；本规则只管独立的 Grok 网页版、Grok App 和 xAI API。`grok.x.com` 也收在本规则里，因为 X 规则的 `x.com` 后缀同样能匹配它，想让它走本规则时把本规则写在 X 规则**之前**。xAI 与 X 同属 SpaceX 旗下，但是两个不同的服务，所以分成两个规则、互不包含。
- **包含 Cursor（Grok Build）**：2026 年 SpaceX 收购 Cursor 的母公司 Anysphere，Cursor 改名 Grok Build，官方文档搬到 `docs.grok.com`，登录改到 SpaceXAI 的账号系统（`accounts.spacexsi.com`，过渡期也用 `accounts.x.ai`），终端版直接调用 `grok.com` / `x.ai` 上的接口，所以并进本规则。编辑器接口、插件市场、下载仍用原来的 `cursor.sh`、`cursor.com`、`cursorapi.com`、`cursor-cdn.com`、`cursorvm.com` 域名，以及 Cursor 专用的 AWS S3（`anysphere-binaries`、`agent-stores`）和 Azure Blob 主机。不收错误统计和插件图标用的共用服务（Sentry、Vercel Blob）。
- 进程规则收 Grok / Cursor 编辑器和 Cursor CLI（`cursor-agent`）、Grok 安卓版。**用进程规则时编辑器的全部流量都会走本规则**，包括装的扩展、内置浏览器预览等；终端里运行的命令是独立进程，不受影响。
- 没有 IP 规则：grok.com 和 api.x.ai 在 Cloudflare 上，Cursor 的接口在 AWS 和 Cloudflare 上（官方明确不公布 IP、建议按域名放行），IP 都是多家网站共用的。xAI 自己的 AS400297 只有一个 `/24`，看不出 Grok 服务在用，暂不收录。

## 数据来源

- 官方开源客户端：[xai-org/xai-sdk-python](https://github.com/xai-org/xai-sdk-python/blob/main/src/xai_sdk/client.py)（`api.x.ai`、`management-api.x.ai`、`console.x.ai`）
- 官方：[xAI 文档](https://docs.x.ai/)（现已跳转到 `docs.grok.com`）、[登录用到的域名](https://docs.grok.com/x-subscription/sign-in-domains)（`auth.grok.com`、`grokusercontent.com`、`accounts.spacexsi.com` 等）、Grok Build [网络配置](https://docs.grok.com/build/agents-window/enterprise/network-configuration)（原 cursor.com/docs/enterprise/network-configuration）、[Cursor 论坛：未写进文档的域名](https://forum.cursor.com/t/cursor-connects-to-multiple-undocumented-domains/162860)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/xai)（`xai`、`cursor`）
- [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/cursor.list)（Cursor）
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `grok`）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Twitter)（`grok.com` 收在 Twitter 规则里）（交叉核对）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Twitter%2C%20Inc..json)（`grok.com`、`x.ai` 归在 Twitter, Inc. 实体下）
- 官方网页版：[grok.com](https://grok.com/)、[cursor.com](https://cursor.com/)（每周审计读取网页及其脚本里引用的域名）
