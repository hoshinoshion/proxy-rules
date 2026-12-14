<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 测速（国外）

国外测速网站与测速服务器：Ookla Speedtest（含各地测速节点）、Cloudflare 测速、nPerf、LibreSpeed、M-Lab、Hetzner 等主机商测速点，以及各国运营商、监管机构的测速网站

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://www.speedtest.net |
| 探索时间 | 2026-12-14 |
| 建议策略 | `自建` |
| 源文件 | [`data/services/speedtest.txt`](../../../data/services/speedtest.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 304 |
| DOMAIN-KEYWORD | 1 |
| **合计** | **307** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [speedtest.yaml](./speedtest.yaml) | classical | 307 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest/speedtest.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/speedtest/speedtest.yaml) |
| [speedtest_domain.txt](./speedtest_domain.txt) | domain | 306 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest/speedtest_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/speedtest/speedtest_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  speedtest:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest/speedtest.yaml
    path: ./rules/speedtest.yaml
    interval: 86400

rules:
  - RULE-SET,speedtest,自建
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉关键词规则）：

```yaml
rule-providers:
  speedtest-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/speedtest/speedtest_domain.txt
    path: ./rules/speedtest_domain.txt
    interval: 86400

rules:
  - RULE-SET,speedtest-domain,自建
```


## 注意事项

- **为什么单独做**：不少机场会屏蔽测速网站。常见的 V2bX 节点安装脚本（InazumaV 版）默认按正则屏蔽域名里含 `speedtest`、`fast` 的网站；测速流量大，也有机场在使用条款里禁止。用自建代理测速可以测出自建线路的真实速度。示例里的策略组 `自建` 换成你自己指向自建服务器的策略组。
- **要写在 [测速（国内）](../speedtest-cn/) 之后**：本规则用关键词 `speedtest` 匹配 Ookla 分布在各地运营商的测速节点（主机名大多含 speedtest），国内的 `speedtest.cn` 等也含这个词，国内测速规则写在前面才能直连。
- `fast.com` 是 Netflix 的测速网站，测速流量走 Netflix 的视频 CDN，已收在 [Netflix](../netflix/) 规则里，本规则不重复收录；Google Fiber 测速 `speed.googlefiber.net` 同理在 [Google](../google/) 规则里。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-speedtest)（`category-speedtest` 中不带 `@cn` 的条目，含 `ookla-speedtest`、`openspeedtest`）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Speedtest)（`Speedtest`，含关键词 `speedtest`）
- 机场屏蔽依据：[V2bX-script（InazumaV）](https://github.com/InazumaV/V2bX-script/blob/master/initconfig.sh) 与 [V2bX-script（wyx2685）](https://github.com/wyx2685/V2bX-script/blob/master/initconfig.sh) 生成的默认路由屏蔽规则；[DuyaoSS：部分机场的 TOS 或审计规则](https://www.duyaoss.com/archives/2706/)
