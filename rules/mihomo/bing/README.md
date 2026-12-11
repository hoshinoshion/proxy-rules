<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 必应

必应国际版（Bing）：搜索、图片、视频、新闻、词典与翻译、必应地图、Bing Image Creator、必应接口，以及必应的图片和静态资源 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.bing.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Microsoft](../microsoft/) |
| 源文件 | [`data/services/bing.txt`](../../../data/services/bing.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 11 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [bing.yaml](./bing.yaml) | classical | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bing/bing.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bing/bing.yaml) |
| [bing_domain.txt](./bing_domain.txt) | domain | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bing/bing_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bing/bing_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  bing:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bing/bing.yaml
    path: ./rules/bing.yaml
    interval: 86400

rules:
  - RULE-SET,bing,必应
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  bing-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bing/bing_domain.txt
    path: ./rules/bing_domain.txt
    interval: 86400

rules:
  - RULE-SET,bing-domain,必应
```

- 示例里的 `必应` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Microsoft 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Microsoft 之前，否则会被它先匹配。

## 注意事项

- **想用国际版就走代理**：必应国内版和国际版都在 `bing.com` 下。`www.bing.com` 按访问的 IP 判断，大陆 IP 会被跳到国内版 `cn.bing.com`，所以本规则要指向代理节点（选哪个地区，搜索结果就偏向哪个地区）。
- **同时用国内版时**：把 [微软中国](../microsoft-cn/) 规则写在本规则**之前**并设为直连，`cn.bing.com` 就会直连。不想用国际版、只用国内版的话，不需要本规则（[Microsoft](../microsoft/) 合集设直连就行）。
- 本规则已被 Microsoft 合集包含。Copilot 在必应域名下的接口（`sydney.bing.com`、`edgeservices.bing.com`）在 [Microsoft Copilot](../microsoft-copilot/) 规则里，要让 Copilot 走别的节点时把它写在本规则之前。
- 图片和静态资源 CDN（`th.bing.com`、`r.bing.com`、`*.mm.bing.net`）国内版也在用，在国内有节点，直连也能正常加载；为了简单也收在本规则里随国际版走代理。不收 v2fly 里只做跳转的活动 / 品牌保护域名（`bingworld.com`、`bingagencyawards.com` 等）。没有单独的 IP 规则：必应跑在微软全球边缘网络上，和其他微软服务共用 IP。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/bing)（不收 `@cn` 国内版条目和品牌保护域名，国内版见微软中国规则）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Bing)（交叉核对）
- 国内节点：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/accelerated-domains.china.conf)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/domainset/cdn.conf)（判断哪些必应主机在国内有节点）
- 官方网页版：[www.bing.com](https://www.bing.com/)（每周审计读取网页及其脚本里引用的域名）
