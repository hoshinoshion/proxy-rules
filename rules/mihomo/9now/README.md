<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 9Now

澳大利亚 Nine 电视网的免费流媒体 9Now：网页、App 接口与登录

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.9now.com.au |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/9now.txt`](../../../data/services/9now.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **4** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [9now.yaml](./9now.yaml) | classical | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/9now/9now.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/9now/9now.yaml) |
| [9now_domain.txt](./9now_domain.txt) | domain | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/9now/9now_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/9now/9now_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  9now:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/9now/9now.yaml
    path: ./rules/9now.yaml
    interval: 86400

rules:
  - RULE-SET,9now,9Now
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  9now-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/9now/9now_domain.txt
    path: ./rules/9now_domain.txt
    interval: 86400

rules:
  - RULE-SET,9now-domain,9Now
```

- 示例里的 `9Now` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **9Now 只允许澳大利亚 IP 观看，请把本规则指向澳大利亚节点。**
- Nine 账号登录 `login.nine.com.au` 一并收录；`nine.com.au` 其他部分是 Nine 的新闻网站，在[国际外文媒体](../news-intl/)规则里，两者指向不同节点时把本规则写在前面。同属 Nine 的付费流媒体 Stan 见 [Stan](../stan/) 规则。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-media)（`9now.com.au`）
- 社区工具：[yt-dlp 的 9Now 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/ninenow.py)、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（9Now 地区检测）
- 官方网页版：[www.9now.com.au/](https://www.9now.com.au/)、[www.9now.com.au/live](https://www.9now.com.au/live)（并顺着页面链接读帮助、支持设备等子页面）
