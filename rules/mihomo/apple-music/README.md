<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Apple Music

Apple Music（含 Apple Music Classical、Apple Music 网页版 music.apple.com、MusicKit）的曲库接口、音频与音乐视频流

| 项目 | 内容 |
| --- | --- |
| 分类 | 音乐 |
| 官网 | https://music.apple.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 源文件 | [`data/services/apple-music.txt`](../../../data/services/apple-music.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 7 |
| DOMAIN-SUFFIX | 4 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [apple-music.yaml](./apple-music.yaml) | classical | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-music/apple-music.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-music/apple-music.yaml) |
| [apple-music_domain.txt](./apple-music_domain.txt) | domain | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-music/apple-music_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-music/apple-music_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  apple-music:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-music/apple-music.yaml
    path: ./rules/apple-music.yaml
    interval: 86400

rules:
  - RULE-SET,apple-music,Apple Music
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  apple-music-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-music/apple-music_domain.txt
    path: ./rules/apple-music_domain.txt
    interval: 86400

rules:
  - RULE-SET,apple-music-domain,Apple Music
```

- 示例里的 `Apple Music` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Apple 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Apple 之前，否则会被它先匹配。

## 注意事项

- **看情况选择直连或代理**：Apple Music 的曲库、价格看的是 Apple 账号的地区，不看 IP。国区账号直连就行；用美区、日区等外区账号时，直连一般也能播放，但部分网络下加载慢、偶尔报「无法连接」，这时把本规则指向和账号同地区的节点会更稳定。
- 本规则已被 [Apple](../apple/) 合集包含。想让 Apple Music 走代理时，把本规则写在 Apple 合集**之前**。同时使用 [Apple TV](../apple-tv/) 时把 Apple TV 写在本规则前面。
- 封面图片（`mzstatic.com`）、登录与购买接口在 Apple 合集和 [App Store](../app-store/) 规则里；它们直连即可，不影响播放。没有单独的 IP 规则：Apple 的 IP 段在 Apple 合集里。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/apple-music)（不收 `applemusic.berlin` 等只做跳转的品牌保护域名）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/AppleMusic)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`apple_streaming`，交叉核对）
- 官方网页版：[music.apple.com](https://music.apple.com/)（每周审计读取网页及其脚本里引用的域名）
