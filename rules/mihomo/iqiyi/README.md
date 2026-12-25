<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 爱奇艺

爱奇艺（iqiyi.com，中国大陆版）：网页、App 接口、视频与图片 CDN、直播，含 PPS 和电视端银河奇异果

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.iqiyi.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [国内流媒体](../streaming-cn/) |
| 源文件 | [`data/services/iqiyi.txt`](../../../data/services/iqiyi.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 18 |
| PROCESS-NAME | 1 |
| **合计** | **19** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [iqiyi.yaml](./iqiyi.yaml) | classical | 19 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/iqiyi/iqiyi.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/iqiyi/iqiyi.yaml) |
| [iqiyi_domain.txt](./iqiyi_domain.txt) | domain | 18 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/iqiyi/iqiyi_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/iqiyi/iqiyi_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  iqiyi:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/iqiyi/iqiyi.yaml
    path: ./rules/iqiyi.yaml
    interval: 86400

rules:
  - RULE-SET,iqiyi,iQIYI
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  iqiyi-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/iqiyi/iqiyi_domain.txt
    path: ./rules/iqiyi_domain.txt
    interval: 86400

rules:
  - RULE-SET,iqiyi-domain,iQIYI
```

- 示例里的 `iQIYI` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内流媒体 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 国内流媒体 之前，否则会被它先匹配。

## 注意事项

- 爱奇艺是国内服务，**一般设为直连**；身在海外看「仅限中国大陆」的内容时，把本规则指向回国节点。
- 海外版 iQIYI（`iq.com`）是另一个服务，见[爱奇艺国际版](../iqiyi-intl/)规则；它有几个接口也在 `iqiyi.com` 下，两者都用时把国际版写在本规则前面。
- 不收部分规则仓库里来源不明的域名、关键词 `qiyi` 和零散的 IP（多是 Akamai、运营商的共用 IP）。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/iqiyi)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/iQIYI)（人工筛选）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`iqiyi`）
- 社区工具：[yt-dlp 的爱奇艺提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/iqiyi.py)、[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/iqiyi.py)（爱奇艺直播源）
- 官方网页版：[www.iqiyi.com/](https://www.iqiyi.com/)
