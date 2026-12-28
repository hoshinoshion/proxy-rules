<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 中文 PT 站

中文私有 BT 站（PT 站）的网页与 Tracker：M-Team（馒头）、HDSky、CHDBits（彩虹岛）、OurBits、TTG、HDChina、春天、猫站、皇后、观众、海胆、朱雀、U2、天雪、红叶、青蛙、BTSchool 等，以及北邮人、TJUPT（北洋园）、葡萄（上海交大）等教育网 PT 站

| 项目 | 内容 |
| --- | --- |
| 分类 | 下载 |
| 官网 | https://github.com/v2fly/domain-list-community/blob/master/data/category-pt |
| 探索时间 | 2026-12-14 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/pt-zh.txt`](../../../data/services/pt-zh.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 169 |
| **合计** | **169** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [pt-zh.list](./pt-zh.list) | RULE-SET | 169 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/pt-zh/pt-zh.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/pt-zh/pt-zh.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/pt-zh/pt-zh.list,DIRECT
```


## 注意事项

- 建议直连：Tracker 按来源 IP 记录地址，多数站点也不允许通过代理汇报。
- 含各站的 Tracker，包括独立域名的（如观众的 `cinefiles.info`）。
- 含教育网 PT 站，其中部分只对校园网开放。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-pt)（`category-pt` 中的中文站，含高校站点）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PrivateTracker)（`PrivateTracker` 中的中文站，补充 v2fly 未收录的站点）
- [Prowlarr/Indexers](https://github.com/Prowlarr/Indexers)（站点定义中的中文站）
- [PT-depiler](https://github.com/pt-plugins/PT-depiler)（站点定义中的中文站，以及关站标记）
- [pt-plugins/monitor](https://github.com/pt-plugins/monitor)（站点可用性监控）
