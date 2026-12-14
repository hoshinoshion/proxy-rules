<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 教育网 PT 站

高校教育网内的 PT 站：北邮人 BT、TJUPT（北洋园）、华科 HUDBT、六维空间（东北大学）、葡萄（上海交大）、南洋 PT（西安交大）、BitPT（北京理工）等

| 项目 | 内容 |
| --- | --- |
| 分类 | 下载 |
| 官网 | https://bt.byr.cn |
| 探索时间 | 2026-12-14 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/pt-edu.txt`](../../../data/services/pt-edu.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 9 |
| **合计** | **9** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [pt-edu.list](./pt-edu.list) | RULE-SET | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/pt-edu/pt-edu.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/pt-edu/pt-edu.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/pt-edu/pt-edu.list,DIRECT
```


## 注意事项

- 建议直连，部分站点只对校园网开放。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-pt)（`category-pt` 中的高校站点，人工挑出）
- [Prowlarr/Indexers](https://github.com/Prowlarr/Indexers)（站点定义中的教育网站点）
- [PT-depiler](https://github.com/pt-plugins/PT-depiler)（站点定义中的教育网站点，以及关站标记）
- [pt-plugins/monitor](https://github.com/pt-plugins/monitor)（站点可用性监控）
