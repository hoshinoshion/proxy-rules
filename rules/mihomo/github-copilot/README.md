<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# GitHub Copilot

GitHub Copilot 的代码补全、Chat、Copilot CLI、Copilot 编码智能体（云端会话）、代码引用检测与用量报告接口

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://github.com/features/copilot |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [GitHub](../github/) |
| 源文件 | [`data/services/github-copilot.txt`](../../../data/services/github-copilot.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 7 |
| DOMAIN-SUFFIX | 1 |
| DOMAIN-KEYWORD | 2 |
| **合计** | **10** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [github-copilot.yaml](./github-copilot.yaml) | classical | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github-copilot/github-copilot.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/github-copilot/github-copilot.yaml) |
| [github-copilot_domain.txt](./github-copilot_domain.txt) | domain | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github-copilot/github-copilot_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/github-copilot/github-copilot_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  github-copilot:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github-copilot/github-copilot.yaml
    path: ./rules/github-copilot.yaml
    interval: 86400

rules:
  - RULE-SET,github-copilot,GitHub Copilot
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉关键词规则）：

```yaml
rule-providers:
  github-copilot-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github-copilot/github-copilot_domain.txt
    path: ./rules/github-copilot_domain.txt
    interval: 86400

rules:
  - RULE-SET,github-copilot-domain,GitHub Copilot
```

- 示例里的 `GitHub Copilot` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 GitHub 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 GitHub 之前即可。

## 注意事项

- **还要同时使用 [GitHub](../github/) 规则**（或让 GitHub 能正常访问）：Copilot 登录和取令牌走 `github.com`、`api.github.com`（`/copilot_internal/` 接口），网页版 Copilot Chat 就在 `github.com/copilot` 里，这些是 GitHub 共用的域名，只收在 GitHub 规则里。本规则已被 GitHub 合集包含，想让 Copilot 单独走别的节点（如 Claude、Gemini 等模型要求的地区）时写在 GitHub 之前。
- Copilot 的模型接口（`api.githubcopilot.com`、`api.individual.githubcopilot.com`、`api.business.githubcopilot.com` 等）都在 `githubcopilot.com` 下。云端会话的实时推送用 Azure Web PubSub（`production-copilot-host-*.webpubsub.azure.com`，主机名按区域编号），用关键词匹配。
- 不收微软共用的实验配置服务 `default.exp-tas.com`（VS Code 等也在用，被拦不影响 Copilot 使用）和用量报告用的 `usagereports*.blob.core.windows.net`（主机名不固定，只有企业管理员下载报告时用到）。没有单独的 IP 规则：Copilot 的 IP 段在 GitHub 合集的官方网段里。

## 数据来源

- 官方：GitHub [Copilot 放行清单参考](https://docs.github.com/en/copilot/reference/copilot-allowlist-reference)、GitHub [meta 接口](https://api.github.com/meta)（`domains.copilot`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/github-copilot)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Copilot)、[VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/copilot.list)（交叉核对；这两份把微软 Copilot、Bing 和 ChatGPT 混在一起，只取 GitHub Copilot 部分）
- 专门列表：[521xueweihan/GitHub520](https://github.com/521xueweihan/GitHub520)（`api.individual.githubcopilot.com`）
