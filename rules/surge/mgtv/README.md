<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 芒果TV

湖南广电旗下的芒果TV：网页、App 接口、视频与图片 CDN，含芒果TV 国际版

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.mgtv.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [国内流媒体](../streaming-cn/) |
| 源文件 | [`data/services/mgtv.txt`](../../../data/services/mgtv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 1 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [mgtv.list](./mgtv.list) | RULE-SET | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/mgtv/mgtv.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/mgtv/mgtv.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/mgtv/mgtv.list,MGTV
```

- 示例里的 `MGTV` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内流媒体 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 国内流媒体 之前，否则会被它先匹配。

## 注意事项

- 芒果TV 是国内服务，**一般设为直连**；身在海外看「仅限中国大陆」的内容时，把本规则指向回国节点。芒果TV 国际版和中国大陆版共用域名，按域名无法分开。
- 不收湖南有线、湖南 IPTV 等运营商的域名。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/hunantv)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/HunanTV)
- 社区工具：[yt-dlp 的芒果TV 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/mgtv.py)
- 官方网页版：[www.mgtv.com/](https://www.mgtv.com/)
