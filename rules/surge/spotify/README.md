<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Spotify

Spotify 网页、客户端、API 与音频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 音乐 |
| 官网 | https://www.spotify.com |
| 源文件 | [`data/services/spotify.txt`](../../../data/services/spotify.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 6 |
| DOMAIN-SUFFIX | 22 |
| DOMAIN-KEYWORD | 1 |
| PROCESS-NAME | 3 |
| **合计** | **32** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [spotify.list](./spotify.list) | RULE-SET | 32 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/spotify/spotify.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/spotify/spotify.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/spotify/spotify.list,Spotify
```

## 注意事项

- Spotify 的 AS8403 目前不宣告任何 IP 段，服务托管在 Google Cloud 与第三方 CDN 上，因此只提供域名规则。
- 含 `spotify` 关键词兜底，用于匹配各地区 CDN 上名字带 spotify 的主机；使用 mihomo domain 规则集时这部分会缺失。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/spotify)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Spotify)
