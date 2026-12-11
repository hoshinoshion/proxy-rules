<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Apple TV

Apple TV App 与 tv.apple.com 网页版：Apple TV（2025-10 前叫 Apple TV+）原创剧集、F1、MLS Season Pass 等体育直播、频道订阅与影片购买租借的播放接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://tv.apple.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 源文件 | [`data/services/apple-tv.txt`](../../../data/services/apple-tv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 8 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **9** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [apple-tv.yaml](./apple-tv.yaml) | classical | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-tv/apple-tv.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-tv/apple-tv.yaml) |
| [apple-tv_domain.txt](./apple-tv_domain.txt) | domain | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-tv/apple-tv_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-tv/apple-tv_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  apple-tv:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-tv/apple-tv.yaml
    path: ./rules/apple-tv.yaml
    interval: 86400

rules:
  - RULE-SET,apple-tv,Apple TV
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  apple-tv-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-tv/apple-tv_domain.txt
    path: ./rules/apple-tv_domain.txt
    interval: 86400

rules:
  - RULE-SET,apple-tv-domain,Apple TV
```

- 示例里的 `Apple TV` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Apple 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Apple 之前，否则会被它先匹配。

## 注意事项

- **需要代理**：Apple TV 在中国大陆没有上线，片库和能否播放按出口 IP 所在地区判断（还要求 Apple 账号是开通了 Apple TV 的地区），把本规则指向和你账号同地区的节点（如美区账号指美国节点）。F1 只在美国播出，MLS 等体育节目也有地区限制。
- 本规则已被 [Apple](../apple/) 合集包含。Apple 合集通常设为直连，本规则要写在 Apple 合集**之前**才会生效。同时使用 [Apple Music](../apple-music/) 时把本规则写在它前面：`tv.applemusic.com` 也能被 Apple Music 的 `applemusic.com` 后缀匹配。
- 播放许可（`play-edge.itunes.apple.com`）、节目信息（`uts-api.itunes.apple.com`）和视频流（`hls*.itunes.apple.com`、`*.tv.apple.com`）都在 `itunes.apple.com` / `tv.apple.com` 下的具体主机上，没有收整个 `itunes.apple.com`（那里还有 App Store、Apple Music 等）。登录、Apple 账号和图片（`mzstatic.com`）走 Apple 合集，直连即可。没有单独的 IP 规则：Apple 的 IP 段在 Apple 合集里。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/apple-tvplus)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/AppleTV)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/AppleTV.list)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`apple_streaming`，交叉核对）
- 流量识别库：[Netify Apple TV](https://www.netify.ai/resources/applications/apple-tv)（`hls-svod.itunes.apple.com` 等视频主机，人工核对）
- 官方网页版：[tv.apple.com](https://tv.apple.com/)（每周审计读取网页及其脚本里引用的域名）
