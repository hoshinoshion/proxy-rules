<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 中文 PT 站

中文私有 BT 站（PT 站）的网页与 Tracker：M-Team（馒头）、HDSky、CHDBits（彩虹岛）、OurBits、TTG、HDChina、春天、猫站、皇后、观众、海胆、朱雀、柠檬、U2、天雪、红叶、青蛙、学校等

| 项目 | 内容 |
| --- | --- |
| 分类 | 下载 |
| 官网 | https://github.com/v2fly/domain-list-community/blob/master/data/category-pt |
| 探索时间 | 2026-12-14 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/pt-cn.txt`](../../../data/services/pt-cn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 95 |
| **合计** | **96** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [pt-cn.yaml](./pt-cn.yaml) | classical | 96 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pt-cn/pt-cn.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pt-cn/pt-cn.yaml) |
| [pt-cn_domain.txt](./pt-cn_domain.txt) | domain | 96 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pt-cn/pt-cn_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pt-cn/pt-cn_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  pt-cn:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pt-cn/pt-cn.yaml
    path: ./rules/pt-cn.yaml
    interval: 86400

rules:
  - RULE-SET,pt-cn,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  pt-cn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pt-cn/pt-cn_domain.txt
    path: ./rules/pt-cn_domain.txt
    interval: 86400

rules:
  - RULE-SET,pt-cn-domain,DIRECT
```


## 注意事项

- **建议直连**：按 PT 圈惯例，中文 PT 站即使服务器在海外，也是直连使用：Tracker 按汇报请求的来源 IP 记录你的地址，走代理时记下的是代理 IP，其他用户连不进来（显示「不可连接」），而且多数站点规定只能用自己的 IP 汇报、禁止通过代理做种，违者可能封号。
- **Tracker 也在本规则里**：大多数站点的 Tracker 在本站域名下（如 `tracker.m-team.cc`），少数站点的 Tracker 用单独的域名（如观众的 `cinefiles.info`），一并收录。
- U2（`u2.dmhy.org`）挂在动漫花园的域名下，[种子与磁力搜索站](../torrent-sites/) 只收动漫花园的具体主机名，不会把 U2 带走；教育网 PT 站单独收在 [教育网 PT 站](../pt-edu/)，海外站在 [海外 PT 站](../pt-intl/)。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-pt)（`category-pt` 中的中文站）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PrivateTracker)（`PrivateTracker` 中的中文站，补充 v2fly 未收录的站点）
