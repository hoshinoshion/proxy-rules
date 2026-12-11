<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Prime Video

亚马逊 Prime Video 网页版（primevideo.com）、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.primevideo.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/prime-video.txt`](../../../data/services/prime-video.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 15 |
| DOMAIN-SUFFIX | 5 |
| DOMAIN-KEYWORD | 1 |
| PROCESS-NAME | 1 |
| **合计** | **22** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [prime-video.yaml](./prime-video.yaml) | classical | 22 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/prime-video/prime-video.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/prime-video/prime-video.yaml) |
| [prime-video_domain.txt](./prime-video_domain.txt) | domain | 20 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/prime-video/prime-video_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/prime-video/prime-video_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  prime-video:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/prime-video/prime-video.yaml
    path: ./rules/prime-video.yaml
    interval: 86400

rules:
  - RULE-SET,prime-video,Prime Video
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉关键词规则和进程规则）：

```yaml
rule-providers:
  prime-video-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/prime-video/prime-video_domain.txt
    path: ./rules/prime-video_domain.txt
    interval: 86400

rules:
  - RULE-SET,prime-video-domain,Prime Video
```

- 示例里的 `Prime Video` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **请把本规则指向你的 Prime Video 账号所属地区的节点**：Prime Video 按 IP 判断地区和片库，在账号所属地区以外可能无法播放或片库不同；中国大陆不提供服务。
- **不收 `amazon.com` 等亚马逊购物主域名**，只收 Prime Video 专用的接口主机（`atv-ps*.amazon.*`、`atv-ext*.amazon.com`）。在 `amazon.com` / `amazon.co.jp` 等购物网站里的「Prime Video」页面观看时，网页本身走的是购物网站的域名，不在本规则里，请改用 `primevideo.com` 或 App。
- 不收 `primevideo.tv`、`prime-video.com`、`amazonvideo.cc` 等品牌保护域名（只跳转到主站）。
- 不收 `media-amazon.com`、`ssl-images-amazon.com`（亚马逊购物网站、IMDb 共用的图片 CDN，不限地区）和 `llnwd.net`（Limelight 的共用 CDN）；也不收中国的 `amazonprimevideo.cn`。
- 含关键词 `avoddashs`，匹配名字形如 `*avoddashs*.akamaihd.net` 等的第三方 CDN 视频主机；使用 mihomo domain 规则集时这部分会缺失。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/primevideo)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PrimeVideo)（`PrimeVideo`、`AmazonPrimeVideo`；不收其中的 `www.amazon.com`、`fls-na.amazon.com`、`llnwd.net`）、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（交叉核对）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `amazon_streaming`，只取 Prime Video 部分，其中的 `atv-*` 接口主机其他规则仓库大多没有）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Amazon%20Technologies%2C%20Inc..json)（只取 Prime Video 部分）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Prime Video 地区检测）
- 官方网页版：[www.primevideo.com/](https://www.primevideo.com/)（每周审计读取网页及其脚本里引用的域名）
