<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# OpenRouter

OpenRouter 网页版、聊天室、模型 API（openrouter.ai/api）与登录

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://openrouter.ai |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/openrouter.txt`](../../../data/services/openrouter.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 1 |
| **合计** | **1** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [openrouter.yaml](./openrouter.yaml) | classical | 1 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openrouter/openrouter.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/openrouter/openrouter.yaml) |
| [openrouter_domain.txt](./openrouter_domain.txt) | domain | 1 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openrouter/openrouter_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/openrouter/openrouter_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  openrouter:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openrouter/openrouter.yaml
    path: ./rules/openrouter.yaml
    interval: 86400

rules:
  - RULE-SET,openrouter,OpenRouter
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  openrouter-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/openrouter/openrouter_domain.txt
    path: ./rules/openrouter_domain.txt
    interval: 86400

rules:
  - RULE-SET,openrouter-domain,OpenRouter
```

- 示例里的 `OpenRouter` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- OpenRouter 本身不限制地区，但它会把请求转发给模型厂商，**OpenAI、Anthropic、Google 等厂商的模型会按你访问 OpenRouter 时的 IP 判断地区**，在中国大陆、香港的 IP 上调用会返回「This model is not available in your region」。请把本规则指向这些模型支持的地区的节点。
- OpenRouter 的网页、API 和登录（`clerk.openrouter.ai`）都在 `openrouter.ai` 下，在 Cloudflare 上，没有专用 IP 段，没有 IP 规则。

## 数据来源

- 官方：[OpenRouter 文档](https://openrouter.ai/docs/quickstart)（API 地址 `https://openrouter.ai/api/v1`）、[OpenRouterTeam/ai-sdk-provider](https://github.com/OpenRouterTeam/ai-sdk-provider/blob/main/src/provider.ts)（官方 SDK 的 API 地址）
- [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/openrouter.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)（交叉核对）
- 官方网页版：[openrouter.ai](https://openrouter.ai/)（每周审计读取网页及其脚本里引用的域名）
