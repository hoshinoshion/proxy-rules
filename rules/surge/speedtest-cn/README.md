<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 测速（国内）

国内测速网站与测速服务器：测速网 speedtest.cn、各高校测速站（中科大、南大、上大等），以及 17CE、ITDOG、BOCE 这类国内多节点网络测试工具

| 项目 | 内容 |
| --- | --- |
| 分类 | 网络工具 |
| 官网 | https://www.speedtest.cn |
| 探索时间 | 2026-12-14 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/speedtest-cn.txt`](../../../data/services/speedtest-cn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 21 |
| **合计** | **21** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [speedtest-cn.list](./speedtest-cn.list) | RULE-SET | 21 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/speedtest-cn/speedtest-cn.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/speedtest-cn/speedtest-cn.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/speedtest-cn/speedtest-cn.list,DIRECT
```


## 注意事项

- **建议直连**：国内测速是为了测本地宽带，走代理测不出真实速度。
- **要写在 [测速（国外）](../speedtest/) 之前**：国外测速规则含关键词 `speedtest`，会把 `speedtest.cn` 等也匹配进去。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-speedtest)（`category-speedtest` 中带 `@cn` 的条目）
- 国内多节点网络测试工具（17CE、ITDOG、BOCE）：人工整理
