<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Cursor

Cursor（现名 Grok Build）编辑器与 Agents Window、AI 补全 / Chat / Agent 接口（*.cursor.sh）、Cursor CLI、Cloud Agents 与 Grok Bot 用的云端电脑（cursorvm.com）、插件市场、下载与更新

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://cursor.com |
| 源文件 | [`data/services/cursor.txt`](../../../data/services/cursor.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 6 |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 4 |
| **合计** | **15** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [cursor.yaml](./cursor.yaml) | classical | 15 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cursor/cursor.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/cursor/cursor.yaml) |
| [cursor_domain.txt](./cursor_domain.txt) | domain | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cursor/cursor_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/cursor/cursor_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  cursor:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cursor/cursor.yaml
    path: ./rules/cursor.yaml
    interval: 86400

rules:
  - RULE-SET,cursor,Cursor
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  cursor-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cursor/cursor_domain.txt
    path: ./rules/cursor_domain.txt
    interval: 86400

rules:
  - RULE-SET,cursor-domain,Cursor
```

- 示例里的 `Cursor` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **请把本规则指向模型支持的地区的节点**：Cursor 按 `*.cursor.sh` 接口请求的 IP 判断地区，在中国大陆、香港等地调用 OpenAI、Anthropic、Google 的模型会提示「Model not available in your region」。`cursor.com` 官网本身不限地区。
- **和 xAI 的关系**：2026 年 SpaceX 收购 Cursor 的母公司 Anysphere，Cursor 改名 Grok Build，登录改到 SpaceXAI 的账号系统（`accounts.spacexsi.com`，过渡期也用 `accounts.x.ai`），Grok Build 终端版（TUI）直接调用 `grok.com` / `x.ai` 上的接口。本规则收了这两个登录主机，单独使用也能登录；Grok Build 终端版和 Grok 本身在 [xAI](../xai/) 规则里，两个规则互不包含，想让它们走同一节点就都指向同一个策略组。
- 收录了 Cursor 专用的第三方存储主机（AWS S3 上的 `anysphere-binaries`、`agent-stores` 存储桶，Azure Blob 上的 `cursor.blob.core.windows.net`），只匹配这些主机。不收错误统计和插件图标用的共用服务（Sentry、Vercel Blob）。没有 IP 规则：官方明确不公布 IP、建议按域名放行，接口在 AWS 和 Cloudflare 上，没有专用 IP 段。
- 进程规则收 Cursor 编辑器和 Cursor CLI（`cursor-agent`）。**用进程规则时 Cursor 的全部流量都会走本规则**，包括编辑器里装的扩展、内置浏览器预览等；终端里运行的命令是独立进程，不受影响。

## 数据来源

- 官方：Grok Build [网络配置](https://docs.grok.com/build/agents-window/enterprise/network-configuration)（原 cursor.com/docs/enterprise/network-configuration，需要放行的全部主机名）、[登录用到的域名](https://docs.grok.com/x-subscription/sign-in-domains)、[Cursor 论坛：未写进文档的域名](https://forum.cursor.com/t/cursor-connects-to-multiple-undocumented-domains/162860)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/cursor)
- [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/cursor.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)（交叉核对）
- 官方网页版：[cursor.com](https://cursor.com/)（每周审计读取网页及其脚本里引用的域名）
