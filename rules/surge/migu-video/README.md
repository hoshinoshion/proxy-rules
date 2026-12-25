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
| [migu-video.list](./migu-video.list) | RULE-SET | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/migu-video/migu-video.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/migu-video/migu-video.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/migu-video/migu-video.list,Migu Video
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
