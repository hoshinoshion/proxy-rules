<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 群晖 DDNS

群晖官方 DDNS 服务的域名（synology.me、myds.me、diskstation.me 等），用来访问你自己的群晖 NAS

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/connection_ddns |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/synology-ddns.txt`](../../../data/services/synology-ddns.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 13 |
| **合计** | **13** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [synology-ddns.yaml](./synology-ddns.yaml) | classical | 13 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology-ddns/synology-ddns.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/synology-ddns/synology-ddns.yaml) |
| [synology-ddns_domain.txt](./synology-ddns_domain.txt) | domain | 13 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology-ddns/synology-ddns_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/synology-ddns/synology-ddns_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  synology-ddns:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology-ddns/synology-ddns.yaml
    path: ./rules/synology-ddns.yaml
    interval: 86400

rules:
  - RULE-SET,synology-ddns,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  synology-ddns-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology-ddns/synology-ddns_domain.txt
    path: ./rules/synology-ddns_domain.txt
    interval: 86400

rules:
  - RULE-SET,synology-ddns-domain,DIRECT
```

- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 这些域名解析到**你自己 NAS 的公网 IP**，不是群晖的服务器，**一般设为直连**：走代理时，NAS 在家里内网的话反而连不上，或者绕远路。只有在外面访问、且本地网络连不上家里时才需要指向特定节点。
- 和「群晖 Synology」「群晖 中国」规则没有重叠的域名，写在哪里都可以；Apple 合集等直连规则也不包含它们。
- QuickConnect 地址（`xxx.quickconnect.to` / `.cn`）不在这里，它们在群晖规则里。

## 数据来源

- 官方：[群晖知识中心：DDNS 设置](https://kb.synology.com/en-global/DSM/help/DSM/AdminCenter/connection_ddns)（DSM 里「服务提供商：Synology」可选的域名，人工核对）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/synology)（「Synology DDNS」部分）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Synology)（交叉核对）
