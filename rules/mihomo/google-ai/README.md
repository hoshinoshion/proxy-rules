<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Google AI

Google 的全部 AI 服务：Gemini（网页版、App、Workspace 侧边栏）、Gemini API 与 Google AI Studio、Vertex AI、Gemini Enterprise、Gemini Code Assist / Gemini CLI、NotebookLM、Antigravity、Jules、Firebase Studio、Colab、Google Labs（Flow、Whisk 等）、Opal、Stitch、Google Cloud 的 AI 接口（语音、视觉、翻译、自然语言等）、Dialogflow、Kaggle、TensorFlow 与 Google DeepMind / Google Research

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://ai.google |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Google](../google/) |
| 源文件 | [`data/services/google-ai.txt`](../../../data/services/google-ai.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 33 |
| DOMAIN-SUFFIX | 59 |
| DOMAIN-KEYWORD | 2 |
| PROCESS-NAME | 3 |
| **合计** | **97** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [google-ai.yaml](./google-ai.yaml) | classical | 97 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google-ai/google-ai.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/google-ai/google-ai.yaml) |
| [google-ai_domain.txt](./google-ai_domain.txt) | domain | 92 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google-ai/google-ai_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/google-ai/google-ai_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  google-ai:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google-ai/google-ai.yaml
    path: ./rules/google-ai.yaml
    interval: 86400

rules:
  - RULE-SET,google-ai,Google AI
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  google-ai-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/google-ai/google-ai_domain.txt
    path: ./rules/google-ai_domain.txt
    interval: 86400

rules:
  - RULE-SET,google-ai-domain,Google AI
```

- 示例里的 `Google AI` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Google 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Google 之前即可。

## 注意事项

- **请把本规则指向 Gemini 支持的地区的节点**（中国大陆、香港等地不提供 Gemini）：Gemini 网页版、App、Gemini API 和多数 Google AI 产品按访问时的 IP 判断地区，不支持的地区会提示「不可用」或返回 `User location is not supported`。
- **还要同时使用 [Google](../google/) 规则**：AI 产品的页面要加载 `www.google.com`、`accounts.google.com`（登录）、`gstatic.com`、`googleapis.com` 上的通用接口等 Google 共用域名（见 Google 官方 [Gemini 防火墙设置](https://support.google.com/a/answer/15627649)），这些只收在 Google 规则里。本规则已被 Google 合集包含，想让 AI 单独走别的节点时写在 Google 之前。
- Gemini 偶尔会把请求转到 `www.google.com/sorry/…` 做人机验证，并核对两边的 IP 是否一致。如果本规则和 Google 走了不同出口 IP，验证后可能又被转回来。遇到这种情况，让 Google 规则暂时走和本规则相同的节点。
- 不收：Google 搜索里的 AI 模式 / AI 概览（就在 `www.google.com` 里）、Google 翻译网页版（`translate.google.com`）和 Google 智能镜头（Google 规则）；但 Chrome 网页翻译用的 `translate.googleapis.com` 是 Cloud Translation 接口，在本规则里，会跟着本规则的节点走。Colab 的运行时连接经过 Google 共用的 `*.googleusercontent.com`，这部分也在 Google 规则里。Vertex AI 区域接口（如 `us-central1-aiplatform.googleapis.com`）和 Gemini Enterprise 接口（`*discoveryengine*`）主机名太多，用关键词匹配。
- 没有 IP 规则：Google AI 服务和其他 Google 服务共用前端服务器，没有专用 IP 段；Google 的自有 IP 段在 Google 合集里。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/google-deepmind)（`google-deepmind`，`google-gemini` 是它的别名）；Kaggle、TensorFlow、Dialogflow 等取自 v2fly `google`
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)、[VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/google-ai.list)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Gemini)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Gemini.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对；blackmatrix7 / ACL4SSR 里的 `apis.google.com` 属于 Google 共用服务，不收）
- 官方：Google Workspace [Gemini 应用防火墙设置](https://support.google.com/a/answer/15627649)、Gemini Code Assist [网络访问控制](https://docs.cloud.google.com/gemini/docs/codeassist/network-access)（`cloudcode-pa.googleapis.com`）、Gemini Enterprise [专用界面访问](https://docs.cloud.google.com/gemini/enterprise/docs/private-ui-access)（`discoveryengine`、`vertexaisearch` 主机）、[Colab API](https://developers.google.com/colab/api/reference/mcp)（`colaboratory.googleapis.com`）
- 官方开源客户端：[google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)（Code Assist 接口）、[googleapis/python-genai](https://github.com/googleapis/python-genai)（Gemini API 与 Vertex AI 接口）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Gemini 地区检测）
