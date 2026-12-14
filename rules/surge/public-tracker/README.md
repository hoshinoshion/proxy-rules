<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 公共 Tracker

公开 BT Tracker 服务器：opentrackr、Stealth.si、demonii、torrent.eu.org、itzmx 等，以及各大公共 Tracker 列表里常年可用的 Tracker 主机

| 项目 | 内容 |
| --- | --- |
| 分类 | 下载 |
| 官网 | https://github.com/ngosang/trackerslist |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/public-tracker.txt`](../../../data/services/public-tracker.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 221 |
| DOMAIN-SUFFIX | 70 |
| **合计** | **291** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [public-tracker.list](./public-tracker.list) | RULE-SET | 291 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/public-tracker/public-tracker.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/public-tracker/public-tracker.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/public-tracker/public-tracker.list,公共 Tracker
```

- 示例里的 `公共 Tracker` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- BT 客户端向 Tracker 汇报时会带上出口 IP，走代理时 Tracker 记下的是代理 IP，其他用户按这个地址连不到你。所以一般直连；只有被墙的 Tracker 才需要代理（这类 Tracker 本来就连不上，走代理至少能拿到其他用户的地址）。P2P 下载流量直接连各个用户的 IP，域名规则管不到。
- 公共 Tracker 大多是个人维护的域名，经常更换和失效。只收完整主机名（不把动态域名、主机商的反向解析域名整个收进来）；每周审计按上游列表增删。PT 站和种子站自己的 Tracker 分别在 [中文 PT 站](../pt-cn/)、[海外 PT 站](../pt-intl/)、[种子与磁力搜索站](../torrent-sites/)。

## 数据来源

- [ngosang/trackerslist](https://github.com/ngosang/trackerslist)（`trackers_all.txt`，每天测试可用性的公共 Tracker 列表）
- [XIU2/TrackersListCollection](https://github.com/XIU2/TrackersListCollection)（`all.txt`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-public-tracker)（`category-public-tracker`）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PrivateTracker)（`PrivateTracker` 中的公共 Tracker 主机）
