<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Reddit

Reddit 网页版与 App：主站、图片与视频（redd.it）、静态资源、媒体上传、帮助中心、状态页与 Reddit 公司网站

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.reddit.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/reddit.txt`](../../../data/services/reddit.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 11 |
| **合计** | **12** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [reddit.list](./reddit.list) | RULE-SET | 12 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/reddit/reddit.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/reddit/reddit.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/reddit/reddit.list,Reddit
```

- 示例里的 `Reddit` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- Reddit 会拦截部分机房和代理 IP，被拦时换个节点。Reddit 没有自有 IP 段，只有域名规则。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/reddit)（`reddit`）、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Reddit)（`Reddit`，不收其中挂在 Behance、Dropbox CDN 下的旧条目）
