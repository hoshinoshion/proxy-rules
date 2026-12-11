<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 群晖 中国

群晖中国（中国大陆版）：synology.cn 官网与群晖中国账户、中国区套件与系统更新、QuickConnect 中国区中继

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.synology.cn |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/synology-cn.txt`](../../../data/services/synology-cn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [synology-cn.yaml](./synology-cn.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology-cn/synology-cn.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/synology-cn/synology-cn.yaml) |
| [synology-cn_domain.txt](./synology-cn_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology-cn/synology-cn_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/synology-cn/synology-cn_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  synology-cn:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology-cn/synology-cn.yaml
    path: ./rules/synology-cn.yaml
    interval: 86400

rules:
  - RULE-SET,synology-cn,群晖 中国
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  synology-cn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/synology-cn/synology-cn_domain.txt
    path: ./rules/synology-cn_domain.txt
    interval: 86400

rules:
  - RULE-SET,synology-cn-domain,群晖 中国
```

- 示例里的 `群晖 中国` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 中国大陆版 NAS 和群晖中国账户用这些域名，**一般设为直连**。国际站见「群晖 Synology」规则，两个规则没有重叠的域名。
- 和国际版一样，不收 DDNS 域名，见「群晖 Synology」规则的说明。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/synology)（带 `@cn` 的部分）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Synology)（交叉核对）
- 社区整理：[007revad/Synology_enable_M2_volume Wiki：群晖更新服务器](https://github.com/007revad/Synology_enable_M2_volume/wiki/Synology-Update-sites)（中国区更新服务器 `autoupdate7.synology.cn`、`dataautoupdate7.synology.cn`）
- 官方网页版：[www.synology.cn/](https://www.synology.cn/)（每周审计读取网页及其脚本里引用的域名）
