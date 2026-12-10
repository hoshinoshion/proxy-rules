<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# xAI

Grok 网页版与 App（grok.com）、Grok Imagine、Grokipedia、Grok Build 终端版、xAI API 与开发者控制台（api.x.ai、console.x.ai）、SpaceXAI 账号登录、xAI 官网与文档

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://x.ai |
| 源文件 | [`data/services/xai.txt`](../../../data/services/xai.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 6 |
| PROCESS-NAME | 1 |
| **合计** | **8** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [xai.yaml](./xai.yaml) | classical | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xai/xai.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/xai/xai.yaml) |
| [xai_domain.txt](./xai_domain.txt) | domain | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xai/xai_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/xai/xai_domain.txt) |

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

- **请把本规则指向 Grok 支持的地区的节点**（中国大陆等地不提供服务）：Grok 和 xAI API 按访问时的 IP 判断地区。
- **和 X 的边界**：X 网页版和 X App 里的 Grok 走的是 `x.com` 上的接口，在 [X（Twitter）](../x/) 规则里，没法拆开；本规则只管独立的 Grok 网页版、Grok App 和 xAI API。`grok.x.com` 也收在本规则里，因为 X 规则的 `x.com` 后缀同样能匹配它，想让它走本规则时把本规则写在 X 规则**之前**。xAI 与 X 同属 SpaceX 旗下，但是两个不同的服务，所以分成两个规则、互不包含。
- Cursor（现名 Grok Build）的编辑器接口在单独的 [Cursor](../cursor/) 规则里，两个规则互不包含。本规则收了 SpaceXAI 的账号系统（`spacexsi.com`）和 Grok Build 终端版用到的 `grok.com`、`x.ai` 主机，Cursor 规则也收了登录用的两个主机，单独使用也能登录。
- 没有 IP 规则：grok.com 和 api.x.ai 在 Cloudflare 上，IP 是多家网站共用的。xAI 自己的 AS400297 只有一个 `/24`，看不出 Grok 服务在用，暂不收录。

## 数据来源

- 官方开源客户端：[xai-org/xai-sdk-python](https://github.com/xai-org/xai-sdk-python/blob/main/src/xai_sdk/client.py)（`api.x.ai`、`management-api.x.ai`、`console.x.ai`）
- 官方：[xAI 文档](https://docs.x.ai/)（现已跳转到 `docs.grok.com`）、[登录用到的域名](https://docs.grok.com/x-subscription/sign-in-domains)（`auth.grok.com`、`grokusercontent.com`、`accounts.spacexsi.com` 等）、Grok Build [网络配置](https://docs.grok.com/build/agents-window/enterprise/network-configuration)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/xai)
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `grok`）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Twitter)（`grok.com` 收在 Twitter 规则里）（交叉核对）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Twitter%2C%20Inc..json)（`grok.com`、`x.ai` 归在 Twitter, Inc. 实体下）
- 官方网页版：[grok.com](https://grok.com/)（每周审计读取网页及其脚本里引用的域名）
