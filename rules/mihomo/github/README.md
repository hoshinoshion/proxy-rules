<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# GitHub

GitHub 合集：网页、API、git（HTTPS 与 SSH）、raw / 头像 / Release 下载、GitHub Pages、Gist、Codespaces、Packages（ghcr.io）、Actions 日志与产物、GitHub Desktop、github.dev，含 GitHub Copilot 与 GitHub 官方公布的服务 IP 段

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://github.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 包含 | [GitHub Copilot](../github-copilot/) |
| 官方 IP 列表 | [`data/ip/github.txt`](../../../data/ip/github.txt) |
| 源文件 | [`data/services/github.txt`](../../../data/services/github.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 31 |
| DOMAIN-SUFFIX | 28 |
| DOMAIN-KEYWORD | 2 |
| IP-CIDR | 156 |
| IP-CIDR6 | 2 |
| PROCESS-NAME | 5 |
| **合计** | **224** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [github.yaml](./github.yaml) | classical | 224 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github/github.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/github/github.yaml) |
| [github_domain.txt](./github_domain.txt) | domain | 59 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github/github_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/github/github_domain.txt) |
| [github_ipcidr.txt](./github_ipcidr.txt) | ipcidr | 158 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github/github_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/github/github_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  github:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github/github.yaml
    path: ./rules/github.yaml
    interval: 86400

rules:
  - RULE-SET,github,GitHub
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  github-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github/github_domain.txt
    path: ./rules/github_domain.txt
    interval: 86400
  github-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/github/github_ipcidr.txt
    path: ./rules/github_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,github-domain,GitHub
  - RULE-SET,github-ipcidr,GitHub,no-resolve
```

- 示例里的 `GitHub` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 本规则包含 [GitHub Copilot](../github-copilot/) 规则的全部内容，使用本规则时不需要再单独添加它。想让 Copilot 走不同节点，把 GitHub Copilot 规则写在本规则**之前**，先匹配先生效。
- **Copilot 离不开 GitHub 的共用域名**：登录、`api.github.com`（Copilot 取令牌的 `copilot_internal` 接口就在这里）、`github.githubassets.com` 等只收在本规则里，GitHub Copilot 规则走别的节点时，本规则本身也要走代理或能直连。
- GitHub 在中国大陆通常能直连但不稳定，`raw.githubusercontent.com` 等常被 DNS 污染。IP 规则 = GitHub 官方 [meta 接口](https://api.github.com/meta) 公布的 `web`、`api`、`git`、`pages`、`packages`、`copilot` 网段（含 AS36459、`185.199.108.0/22` 和 GitHub 放在 Azure 上的各地区入口），每周自动刷新。**`git` 走 SSH（`git@github.com`）时没有域名可匹配，要靠 IP 规则**，请用带 IP 的规则。没有收 meta 里 `copilot` 一项中的 `13.107.5.93`（微软全球边缘网络的共用任播地址，多个微软服务共用），也没有收 meta 里的 `actions`（GitHub 托管 Runner 用的 Azure 大段地址）和 `hooks`、`importer`、`dependabot`（GitHub 主动外连用的 IP）。
- 收录了 GitHub 专用的 AWS S3 存储桶（Release 附件、用户上传图片）和 Azure Blob（Actions 日志 `productionresultssa*.blob.core.windows.net`）主机名，只匹配这些主机。不收 npm（`npmjs.com`、`npmjs.org`，虽然也属于 GitHub，但是独立的包管理服务，国内常用镜像）、Electron 官网和 VS Code（`vscode.dev` 属于微软）。

## 数据来源

- 官方：GitHub [meta 接口](https://api.github.com/meta)（`domains` 里的网站、Codespaces、Packages、Actions 域名，以及服务 IP 段，每周自动刷新）、[关于 GitHub 的 IP 地址](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/about-githubs-ip-addresses)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/github)（不收其 include 的 npmjs）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/GitHub)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Github.list)（交叉核对；不收其中的 npm、阿里云 OSS 镜像和 `rawgit.com` 等第三方站点）
- 专门列表：[521xueweihan/GitHub520](https://github.com/521xueweihan/GitHub520)（国内访问 GitHub 用的 hosts，列出了 GitHub 实际用到的主机名）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/GitHub%2C%20Inc..json)
- 官方网页版：[github.com](https://github.com/login)（每周审计读取网页及其脚本里引用的域名）
