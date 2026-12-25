<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 公开 Tracker

公开 BT Tracker 服务器：opentrackr、Stealth.si、demonii、torrent.eu.org、itzmx 等，以及各大公开 Tracker 列表里常年可用的 Tracker 主机

| 项目 | 内容 |
| --- | --- |
| 分类 | 下载 |
| 官网 | https://github.com/ngosang/trackerslist |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/public-tracker.txt`](../../../data/services/public-tracker.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 216 |
| DOMAIN-SUFFIX | 70 |
| **合计** | **286** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [public-tracker.list](./public-tracker.list) | RULE-SET | 286 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/public-tracker/public-tracker.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/public-tracker/public-tracker.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/public-tracker/public-tracker.list,Public Tracker
```

- 示例里的 `Public Tracker` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- Tracker 按来源 IP 记录地址，一般建议直连。
- 只收完整主机名；PT 站和种子站自己的 Tracker 在各自的规则里。

## 数据来源

- [ngosang/trackerslist](https://github.com/ngosang/trackerslist)（`trackers_all.txt`，每天测试可用性的公开 Tracker 列表）
- [XIU2/TrackersListCollection](https://github.com/XIU2/TrackersListCollection)（`all.txt`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-public-tracker)（`category-public-tracker`）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PrivateTracker)（`PrivateTracker` 中的公开 Tracker 主机）
