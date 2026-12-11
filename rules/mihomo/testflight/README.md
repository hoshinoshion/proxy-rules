<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# TestFlight

TestFlight（App 测试版分发）的邀请页、测试版列表与反馈接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://testflight.apple.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 源文件 | [`data/services/testflight.txt`](../../../data/services/testflight.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [testflight.yaml](./testflight.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/testflight/testflight.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/testflight/testflight.yaml) |
| [testflight_domain.txt](./testflight_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/testflight/testflight_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/testflight/testflight_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  testflight:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/testflight/testflight.yaml
    path: ./rules/testflight.yaml
    interval: 86400

rules:
  - RULE-SET,testflight,TestFlight
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  testflight-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/testflight/testflight_domain.txt
    path: ./rules/testflight_domain.txt
    interval: 86400

rules:
  - RULE-SET,testflight-domain,TestFlight
```

- 示例里的 `TestFlight` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Apple 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Apple 之前，否则会被它先匹配。

## 注意事项

- **建议走代理**：大陆网络直连 `testflight.apple.com` 经常打不开邀请链接，或在 TestFlight App 里一直转圈、提示「无法加载」。把本规则指向代理节点即可，不限地区。
- 测试版安装包本身从 Apple 的下载 CDN 下载，在 [Apple 系统更新与下载](../apple-update/) 规则里，直连更快。本规则已被 [Apple](../apple/) 合集包含，要写在 Apple 合集**之前**才会生效。
- 没有收 `beta.apple.com`：那是 Apple 自己的系统测试版计划（Beta Software Program），不是 TestFlight。没有用关键词 `testflight`（会误匹配第三方网站）。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/TestFlight)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/itunes)（`tf-feedback.itunes.apple.com`）
