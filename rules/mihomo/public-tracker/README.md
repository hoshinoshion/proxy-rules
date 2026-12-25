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
| [public-tracker.yaml](./public-tracker.yaml) | classical | 286 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/public-tracker/public-tracker.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/public-tracker/public-tracker.yaml) |
| [public-tracker_domain.txt](./public-tracker_domain.txt) | domain | 286 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/public-tracker/public-tracker_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/public-tracker/public-tracker_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  public-tracker:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/public-tracker/public-tracker.yaml
    path: ./rules/public-tracker.yaml
    interval: 86400

rules:
  - RULE-SET,public-tracker,Public Tracker
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  public-tracker-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/public-tracker/public-tracker_domain.txt
    path: ./rules/public-tracker_domain.txt
    interval: 86400

rules:
  - RULE-SET,public-tracker-domain,Public Tracker
```

- 示例里的 `Public Tracker` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- Tracker 按来源 IP 记录地址，一般建议直连。
- 只收完整主机名；PT 站和种子站自己的 Tracker 在各自的规则里。

## 数据来源

- [ngosang/trackerslist](https://github.com/ngosang/trackerslist)（`trackers_all.txt`，每天测试可用性的公开 Tracker 列表）
- [XIU2/TrackersListCollection](https://github.com/XIU2/TrackersListCollection)（`all.txt`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-public-tracker)（`category-public-tracker`）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PrivateTracker)（`PrivateTracker` 中的公开 Tracker 主机）
