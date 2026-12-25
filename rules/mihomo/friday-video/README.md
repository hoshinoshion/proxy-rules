<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# friDay 影音

台湾远传电信旗下的流媒体 friDay 影音：网页、App 接口与视频

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://video.friday.tw |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/friday-video.txt`](../../../data/services/friday-video.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 1 |
| **合计** | **1** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [friday-video.yaml](./friday-video.yaml) | classical | 1 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/friday-video/friday-video.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/friday-video/friday-video.yaml) |
| [friday-video_domain.txt](./friday-video_domain.txt) | domain | 1 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/friday-video/friday-video_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/friday-video/friday-video_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  friday-video:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/friday-video/friday-video.yaml
    path: ./rules/friday-video.yaml
    interval: 86400

rules:
  - RULE-SET,friday-video,friDay Video
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  friday-video-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/friday-video/friday-video_domain.txt
    path: ./rules/friday-video_domain.txt
    interval: 86400

rules:
  - RULE-SET,friday-video-domain,friDay Video
```

- 示例里的 `friDay Video` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **friDay 影音只允许台湾 IP 观看，请把本规则指向台湾节点。**
- 只收 `video.friday.tw`，不收 `friday.tw` 整个域名（还有 friDay 购物等其他服务）和远传电信的 `fetnet.net`。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/friDay)（人工筛选）、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Friday TW`）
- 官方网页版：[video.friday.tw/](https://video.friday.tw/)
