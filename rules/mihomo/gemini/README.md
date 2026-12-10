<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Gemini

Gemini 网页版与 App、Gemini API、Google AI Studio、Gemini Code Assist / Gemini CLI，以及 Google 的其他 AI 产品（NotebookLM、Antigravity、Jules、Google Labs / Flow、Opal、Stitch、Google DeepMind）

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://gemini.google.com |
| 被包含于 | [Google](../google/) |
| 源文件 | [`data/services/gemini.txt`](../../../data/services/gemini.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 17 |
| DOMAIN-SUFFIX | 37 |
| PROCESS-NAME | 3 |
| **合计** | **57** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [gemini.yaml](./gemini.yaml) | classical | 57 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/gemini/gemini.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/gemini/gemini.yaml) |
| [gemini_domain.txt](./gemini_domain.txt) | domain | 54 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/gemini/gemini_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/gemini/gemini_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  gemini:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/gemini/gemini.yaml
    path: ./rules/gemini.yaml
    interval: 86400

rules:
  - RULE-SET,gemini,Gemini
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  gemini-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/gemini/gemini_domain.txt
    path: ./rules/gemini_domain.txt
    interval: 86400

rules:
  - RULE-SET,gemini-domain,Gemini
```

- 示例里的 `Gemini` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Google 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Google 之前即可。

## 注意事项

- **请把本规则指向 Gemini 支持的地区的节点**（中国大陆、香港等地不提供 Gemini）：Gemini 网页版、App 和 Gemini API 按访问时的 IP 判断地区，不支持的地区会提示「不可用」或返回 `User location is not supported`。Google 的其他 AI 产品（NotebookLM、AI Studio、Antigravity、Labs 等）开放地区与 Gemini 相近，所以放在同一个规则里。
- **还要同时使用 [Google](../google/) 规则**：Gemini 页面要加载 `www.google.com`、`accounts.google.com`（登录）、`gstatic.com`、`googleapis.com` 上的通用接口等 Google 共用域名（见 Google 官方 [Gemini 防火墙设置](https://support.google.com/a/answer/15627649)），这些只收在 Google 规则里。本规则已被 Google 合集包含，Gemini 想走不同节点时写在 Google 之前。
- Gemini 偶尔会把请求转到 `www.google.com/sorry/…` 做人机验证，并核对两边的 IP 是否一致。如果 Gemini 和 Google 走了不同出口 IP，验证后可能又被转回来。遇到这种情况，让 Google 规则暂时走和 Gemini 相同的节点。
- Gemini 在 Gmail、Docs 等 Google Workspace 应用里的侧边栏接口（`appsgenaiserver-pa`）已收录，但这些应用本身属于 Google 规则。Vertex AI（`aiplatform.googleapis.com`）是 Google Cloud 服务，不在本规则里。没有 IP 规则：Gemini 与其他 Google 服务共用前端服务器，没有专用 IP 段。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/google-deepmind)（`google-deepmind`，`google-gemini` 是它的别名）
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Gemini)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Gemini.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对；blackmatrix7 / ACL4SSR 里的 `apis.google.com` 和 `colab` 等关键词属于 Google 共用服务，不收）
- 官方：Google Workspace [Gemini 应用防火墙设置](https://support.google.com/a/answer/15627649)、Gemini Code Assist [网络访问控制](https://docs.cloud.google.com/gemini/docs/codeassist/network-access)（`cloudcode-pa.googleapis.com`）
- 官方开源客户端：[google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli)（Code Assist 接口）、[googleapis/python-genai](https://github.com/googleapis/python-genai)（Gemini API 接口）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Gemini 地区检测）、[VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules)
