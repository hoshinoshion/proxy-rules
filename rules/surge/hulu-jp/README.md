<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Hulu（日本）

日本 Hulu（日本电视台旗下 HJ Holdings 运营）网页、App 接口与视频平台

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.hulu.jp |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/hulu-jp.txt`](../../../data/services/hulu-jp.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 1 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [hulu-jp.list](./hulu-jp.list) | RULE-SET | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/hulu-jp/hulu-jp.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/hulu-jp/hulu-jp.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/hulu-jp/hulu-jp.list,Hulu（日本）
```

- 示例里的 `Hulu（日本）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **Hulu 日本只允许日本 IP 观看，请把本规则指向日本节点。**
- 日本 Hulu 和美国 Hulu 只是同名：2014 年起由日本电视台的 HJ Holdings 运营，账号、接口、CDN 都与美国 Hulu 无关，所以拆成两个规则。美国版见「Hulu（美国）」（`hulu`）。
- `streaks.jp` 是日本电视台系的视频分发平台 STREAKS，Hulu 日本的视频走它；日本其他用它的视频服务也会跟着走日本节点，不影响使用。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/HuluJP)（`HuluJP`）、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Hulu Japan`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/hulu)（只取 `hulu.jp`：v2fly 把日本 Hulu 并在美国 Hulu 里）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Hulu 日本地区检测用的 `id.hulu.jp`）
- 官方网页版：[www.hulu.jp/](https://www.hulu.jp/)（每周审计读取网页及其脚本里引用的域名）
