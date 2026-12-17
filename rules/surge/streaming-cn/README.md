<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 国内流媒体

中国大陆视频流媒体与直播平台合集：哔哩哔哩、爱奇艺、优酷、腾讯视频、芒果TV、央视频、咪咕视频、斗鱼、虎牙、YY、CC 直播

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.bilibili.com |
| 探索时间 | 2026-12-15 |
| 包含 | [哔哩哔哩](../bilibili/)、[斗鱼](../douyu/)、[虎牙](../huya/)、[爱奇艺](../iqiyi/)、[优酷](../youku/)、[腾讯视频](../tencent-video/)、[芒果TV](../mgtv/)、[央视频 / CCTV](../cctv/)、[咪咕视频](../migu-video/)、[YY 直播](../yy/)、[网易 CC 直播](../cc-live/) |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/streaming-cn.txt`](../../../data/services/streaming-cn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 14 |
| DOMAIN-SUFFIX | 150 |
| PROCESS-NAME | 16 |
| **合计** | **180** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [streaming-cn.list](./streaming-cn.list) | RULE-SET | 180 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/streaming-cn/streaming-cn.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/streaming-cn/streaming-cn.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/streaming-cn/streaming-cn.list,DIRECT
```

- 本规则包含上表「包含」里所有规则的全部内容，所有产品走同一策略时不用再添加它们；想让某个产品走别的策略，把它的细分规则写在本规则之前。

## 注意事项

- 在国内建议直连。身在海外、需要看「仅限中国大陆」的内容时，把本合集指向回国节点。
- 爱奇艺国际版、WeTV、哔哩哔哩国际版（BStation）等海外版不在本合集里，见[海外流媒体](../streaming-intl/)合集；爱奇艺国际版有几个接口也在 `iqiyi.com` 下，同时使用时把海外流媒体合集写在本合集前面。

## 数据来源

- 本仓库各国内流媒体、直播规则的合集；交叉核对 [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/ChinaMedia)（`ChinaMedia`）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/ChinaMedia.list)（`ChinaMedia`），用来发现还没有单独规则的服务
