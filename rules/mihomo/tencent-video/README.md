<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 腾讯视频

腾讯视频（v.qq.com）：网页、App 接口、播放与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://v.qq.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [国内流媒体](../streaming-cn/) |
| 源文件 | [`data/services/tencent-video.txt`](../../../data/services/tencent-video.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 7 |
| DOMAIN-SUFFIX | 4 |
| PROCESS-NAME | 1 |
| **合计** | **12** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [tencent-video.yaml](./tencent-video.yaml) | classical | 12 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tencent-video/tencent-video.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tencent-video/tencent-video.yaml) |
| [tencent-video_domain.txt](./tencent-video_domain.txt) | domain | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tencent-video/tencent-video_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tencent-video/tencent-video_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  tencent-video:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tencent-video/tencent-video.yaml
    path: ./rules/tencent-video.yaml
    interval: 86400

rules:
  - RULE-SET,tencent-video,Tencent Video
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  tencent-video-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tencent-video/tencent-video_domain.txt
    path: ./rules/tencent-video_domain.txt
    interval: 86400

rules:
  - RULE-SET,tencent-video-domain,Tencent Video
```

- 示例里的 `Tencent Video` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内流媒体 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 国内流媒体 之前，否则会被它先匹配。

## 注意事项

- 腾讯视频是国内服务，**一般设为直连**；身在海外看「仅限中国大陆」的内容时，把本规则指向回国节点。海外版 WeTV 见 [WeTV](../wetv/) 规则。
- 腾讯视频大量使用腾讯各产品共用的域名（`qq.com`、`gtimg.com`、`qpic.cn` 等），只收视频专用的子域名和主机；不收腾讯云的共用 CDN 主机、广告主机和零散的运营商 IP。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/TencentVideo)（人工筛选）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/TencentVideo.list)
- 社区工具：[yt-dlp 的腾讯视频提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/tencent.py)
- 官方网页版：[v.qq.com/](https://v.qq.com/)
