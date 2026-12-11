<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 群晖 Synology

群晖国际站：官网与帮助中心、Synology 账户、套件与 DSM 系统更新下载、QuickConnect 中继、C2 云服务、文件分享链接

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.synology.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/synology.txt`](../../../data/services/synology.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 5 |
| **合计** | **5** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [synology.yaml](./synology.yaml) | classical | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology/synology.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/synology/synology.yaml) |
| [synology_domain.txt](./synology_domain.txt) | domain | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology/synology_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/synology/synology_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  synology:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology/synology.yaml
    path: ./rules/synology.yaml
    interval: 86400

rules:
  - RULE-SET,synology,群晖 Synology
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  synology-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology/synology_domain.txt
    path: ./rules/synology_domain.txt
    interval: 86400

rules:
  - RULE-SET,synology-domain,群晖 Synology
```

- 示例里的 `群晖 Synology` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 中国大陆版（群晖中国，`synology.cn`、`quickconnect.cn`）见「群晖 中国」规则，两个规则没有重叠的域名。
- **不收 DDNS 域名**（`synology.me`、`myds.me`、`diskstation.me`、`dscloud.me`、`i234.me`、`familyds.com` 等）：这些地址解析到你自己 NAS 的 IP，走代理通常反而连不上家里的 NAS。需要的话自己写一条直连，比如 `DOMAIN-SUFFIX,synology.me,DIRECT`。
- QuickConnect 地址（`xxx.quickconnect.to`）会先尝试直连 NAS，失败才走群晖中继；本规则把它整个交给同一个策略，NAS 在家里内网时建议设为直连。

## 数据来源

- 官方：[群晖知识中心：NAS 运行服务和更新软件时会连接哪些网站](https://kb.synology.com/en-global/DSM/tutorial/What_websites_does_Synology_NAS_connect_to_when_running_services_or_updating_software)（人工核对；页面由脚本渲染，审计读取不了）
- 社区整理：[007revad/Synology_enable_M2_volume Wiki：群晖更新服务器](https://github.com/007revad/Synology_enable_M2_volume/wiki/Synology-Update-sites)（`update7.synology.com`、`global.synologydownload.com` 等）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/synology)（不含 `@cn` 部分和 DDNS 域名）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Synology)（交叉核对）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Synology%20Inc..json)；[Netify：Synology](https://www.netify.ai/resources/applications/synology)（人工核对）
- 官方网页版：[www.synology.com/](https://www.synology.com/)（每周审计读取网页及其脚本里引用的域名）
