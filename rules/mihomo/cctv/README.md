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
| [cctv.yaml](./cctv.yaml) | classical | 42 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cctv/cctv.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/cctv/cctv.yaml) |
| [cctv_domain.txt](./cctv_domain.txt) | domain | 42 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cctv/cctv_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/cctv/cctv_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  cctv:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cctv/cctv.yaml
    path: ./rules/cctv.yaml
    interval: 86400

rules:
  - RULE-SET,cctv,央视频 / CCTV
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  cctv-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/cctv/cctv_domain.txt
    path: ./rules/cctv_domain.txt
    interval: 86400

rules:
  - RULE-SET,cctv-domain,央视频 / CCTV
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
