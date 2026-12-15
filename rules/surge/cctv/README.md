<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 央视频 / CCTV

中央广播电视总台的网络视频：央视网（CCTV、CNTV）、央视频、熊猫频道 iPanda，以及总台的品牌域名

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://tv.cctv.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [国内流媒体](../streaming-cn/) |
| 源文件 | [`data/services/cctv.txt`](../../../data/services/cctv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 42 |
| **合计** | **42** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [cctv.list](./cctv.list) | RULE-SET | 42 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/cctv/cctv.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/cctv/cctv.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/cctv/cctv.list,央视频 / CCTV
```

- 示例里的 `央视频 / CCTV` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内流媒体 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 国内流媒体 之前，否则会被它先匹配。

## 注意事项

- 央视网、央视频是国内服务，**一般设为直连**；身在海外时不少节目和体育赛事因版权只限中国大陆，需要把本规则指向回国节点。
- 不收中国国际广播电台（`cri.cn`）和总台的广告平台。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/cctv)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/CCTV)
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/CCTV.list)
- 社区工具：[yt-dlp 的 CCTV 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/cctv.py)
- 官方网页版：[tv.cctv.com/](https://tv.cctv.com/)
