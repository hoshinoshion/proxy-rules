<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 微软中国

只在中国大陆使用的微软服务：必应国内版（含必应地图、必应词典），世纪互联运营的 Azure、Microsoft 365（Outlook、SharePoint、Teams）、Power BI、Dynamics 365，以及微软中国官网、商城、MSN 中国与 Xbox 国行

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://cn.bing.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Microsoft](../microsoft/) |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/microsoft-cn.txt`](../../../data/services/microsoft-cn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 5 |
| DOMAIN-SUFFIX | 87 |
| **合计** | **92** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [microsoft-cn.yaml](./microsoft-cn.yaml) | classical | 92 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-cn/microsoft-cn.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft-cn/microsoft-cn.yaml) |
| [microsoft-cn_domain.txt](./microsoft-cn_domain.txt) | domain | 92 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-cn/microsoft-cn_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/microsoft-cn/microsoft-cn_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  microsoft-cn:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-cn/microsoft-cn.yaml
    path: ./rules/microsoft-cn.yaml
    interval: 86400

rules:
  - RULE-SET,microsoft-cn,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  microsoft-cn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/microsoft-cn/microsoft-cn_domain.txt
    path: ./rules/microsoft-cn_domain.txt
    interval: 86400

rules:
  - RULE-SET,microsoft-cn-domain,DIRECT
```

- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Microsoft 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Microsoft 之前即可。

## 注意事项

- **必须直连**：这些服务的服务器在中国大陆，走代理反而慢，世纪互联的 Azure、Microsoft 365 还可能拒绝境外 IP。
- **要写在 [必应](../bing/) 规则之前**：必应国内版 `cn.bing.com` 也在 `bing.com` 下，写在前面才能让国内版直连、国际版走代理。本规则已被 [Microsoft](../microsoft/) 合集包含，只用合集（设直连）时不需要单独写；用了必应规则时，要把本规则单独写在必应之前。
- 不收世纪互联 Azure 上客户自己的 CDN 主机（`azchcdn*.com`、`mschcdn.com` 等，相当于其他网站在用的 CDN）。

## 数据来源

- 官方：微软 [由世纪互联运营的 Microsoft 365 端点](https://endpoints.office.com/endpoints/China?clientrequestid=b10c5ed1-bad1-445f-b386-b919946339a7)（官方端点接口）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/microsoft)（`microsoft`、`azure`、`bing`、`msn`、`xbox` 等文件里带 `@cn` 的条目）
- 国内节点：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/accelerated-domains.china.conf)
