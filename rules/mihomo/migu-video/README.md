<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 咪咕视频

中国移动旗下的咪咕视频：网页、App 接口与视频 CDN，含咪咕的其他服务（`migu.cn`）

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.miguvideo.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [国内流媒体](../streaming-cn/) |
| 源文件 | [`data/services/migu-video.txt`](../../../data/services/migu-video.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 3 |
| PROCESS-NAME | 1 |
| **合计** | **4** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [migu-video.yaml](./migu-video.yaml) | classical | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/migu-video/migu-video.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/migu-video/migu-video.yaml) |
| [migu-video_domain.txt](./migu-video_domain.txt) | domain | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/migu-video/migu-video_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/migu-video/migu-video_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  migu-video:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/migu-video/migu-video.yaml
    path: ./rules/migu-video.yaml
    interval: 86400

rules:
  - RULE-SET,migu-video,Migu Video
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  migu-video-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/migu-video/migu-video_domain.txt
    path: ./rules/migu-video_domain.txt
    interval: 86400

rules:
  - RULE-SET,migu-video-domain,Migu Video
```

- 示例里的 `Migu Video` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内流媒体 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 国内流媒体 之前，否则会被它先匹配。

## 注意事项

- 咪咕视频是国内服务，**一般设为直连**；身在海外看体育赛事等「仅限中国大陆」的内容时，把本规则指向回国节点。
- `migu.cn` 是咪咕全站的域名，咪咕音乐、咪咕阅读等也在它下面，一并收录。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Migu)
- 社区工具：[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/migu.py)（咪咕视频直播源）
- 官方网页版：[www.miguvideo.com/](https://www.miguvideo.com/)
