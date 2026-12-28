<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 优酷

阿里巴巴旗下的优酷：网页、App 接口、视频与图片 CDN、直播，含土豆、搜库和电视端酷喵

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.youku.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [国内流媒体](../streaming-cn/) |
| 源文件 | [`data/services/youku.txt`](../../../data/services/youku.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 9 |
| PROCESS-NAME | 1 |
| **合计** | **13** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [youku.yaml](./youku.yaml) | classical | 13 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/youku/youku.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/youku/youku.yaml) |
| [youku_domain.txt](./youku_domain.txt) | domain | 12 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/youku/youku_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/youku/youku_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  youku:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/youku/youku.yaml
    path: ./rules/youku.yaml
    interval: 86400

rules:
  - RULE-SET,youku,Youku
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  youku-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/youku/youku_domain.txt
    path: ./rules/youku_domain.txt
    interval: 86400

rules:
  - RULE-SET,youku-domain,Youku
```

- 示例里的 `Youku` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内流媒体 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 国内流媒体 之前，否则会被它先匹配。

## 注意事项

- 优酷是国内服务，**一般设为直连**；身在海外看「仅限中国大陆」的内容时，把本规则指向回国节点。
- 不收阿里巴巴共用的 `alicdn.com`、`alibaba.com`（只收优酷专用的 `ykimg.alicdn.com`、`wenyu.jubao.alibaba.com`），也不收部分规则仓库里来源不明的域名和阿里云 IP 段。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/youku)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Youku)（人工筛选）
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Youku.list)
- 社区工具：[yt-dlp 的优酷提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/youku.py)、[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/youku.py)（优酷直播源）
- 官方网页版：[www.youku.com/](https://www.youku.com/)
