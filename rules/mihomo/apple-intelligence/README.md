<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Apple Intelligence

Apple Intelligence 的私有云计算（Private Cloud Compute）中继入口，以及判断所在地区的定位接口

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://www.apple.com/apple-intelligence/ |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 源文件 | [`data/services/apple-intelligence.txt`](../../../data/services/apple-intelligence.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 6 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [apple-intelligence.yaml](./apple-intelligence.yaml) | classical | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-intelligence/apple-intelligence.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-intelligence/apple-intelligence.yaml) |
| [apple-intelligence_domain.txt](./apple-intelligence_domain.txt) | domain | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-intelligence/apple-intelligence_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-intelligence/apple-intelligence_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  apple-intelligence:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-intelligence/apple-intelligence.yaml
    path: ./rules/apple-intelligence.yaml
    interval: 86400

rules:
  - RULE-SET,apple-intelligence,Apple Intelligence
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  apple-intelligence-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-intelligence/apple-intelligence_domain.txt
    path: ./rules/apple-intelligence_domain.txt
    interval: 86400

rules:
  - RULE-SET,apple-intelligence-domain,Apple Intelligence
```

- 示例里的 `Apple Intelligence` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Apple 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Apple 之前，否则会被它先匹配。

## 注意事项

- **需要代理（外区设备 / 账号）**：写作工具、图乐园、Siri 的复杂请求等会送到 Apple 的私有云计算（PCC），设备先连 Apple 与 Cloudflare、Fastly 合作运营的 OHTTP 中继（`apple-relay.*`、`cp4.cloudflare.com`）。大陆网络直连这些中继常常超时，把本规则指向代理节点。功能是否开放还按设备地区、Apple 账号地区和 `gspe1-ssl.ls.apple.com` 判断出的所在地区决定。
- **国行版不要用本规则**：2026 年起在中国大陆陆续推出的国行 Apple Intelligence 由阿里巴巴、百度提供模型，走国内的服务，直连即可。
- Siri 与搜索建议的接口（`guzzoni.apple.com`、`*.smoot.apple.com`）官方和 Apple Intelligence 列在一起，但不开 Apple Intelligence 时 Siri 也在用，国内直连可用，所以留在 [Apple](../apple/) 合集里。接入 ChatGPT 的功能走 OpenAI 的服务器，见 [OpenAI](../openai/) 规则。
- `gspe1-ssl.ls.apple.com` 和 [Apple News](../apple-news/) 共用，以写在前面的规则为准，建议两者指向同一地区的节点。本规则已被 [Apple](../apple/) 合集包含，要写在 Apple 合集**之前**才会生效。中继主机托管在 Cloudflare、Fastly 上，没有 IP 规则。

## 数据来源

- 官方：Apple [在企业网络中使用 Apple 产品](https://support.apple.com/en-us/101555)（「Apple Intelligence、Siri 和搜索」一节）、[Private Cloud Compute 安全说明](https://security.apple.com/blog/private-cloud-compute/)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/apple-intelligence)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/apple_intelligence.conf)（交叉核对）
