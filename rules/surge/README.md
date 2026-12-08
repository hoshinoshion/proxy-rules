<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Surge 规则

每个规则目录下有一个 `<规则>.list`，用 `RULE-SET` 引用，包含全部规则类型。`PROCESS-NAME` 规则只在 Surge for Mac 上生效，iOS 会忽略。

共 6 个规则。点击名称进入规则目录查看说明、订阅链接和配置示例。

## 流媒体

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Netflix](./netflix/) | Netflix 网页、客户端、API 与 Open Connect 视频 CDN | 55 | [netflix.list](./netflix/netflix.list) |

## 音乐

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Spotify](./spotify/) | Spotify 网页、客户端、API 与音频 CDN | 33 | [spotify.list](./spotify/spotify.list) |

## 社交

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Meta](./meta/)（合集） | Meta 全家桶合集：Facebook、Messenger、Instagram、WhatsApp、Threads、Meta AI、Quest（Oculus）与 Meta 自有 IP 段 | 190 | [meta.list](./meta/meta.list) |
| [Facebook](./facebook/) | Facebook 与 Messenger 的网页、客户端、API 与图片视频 CDN | 26 | [facebook.list](./facebook/facebook.list) |
| [Instagram](./instagram/) | Instagram 网页、客户端、API 与图片视频 CDN | 14 | [instagram.list](./instagram/instagram.list) |
| [WhatsApp](./whatsapp/) | WhatsApp 消息、通话、媒体文件与网页版 | 10 | [whatsapp.list](./whatsapp/whatsapp.list) |

## 说明

- 所有 IP 规则都带 `no-resolve`，不会为了匹配 IP 而触发 DNS 解析。
- 标注「合集」的规则包含其他规则的全部内容，二者选其一即可，不必重复添加。
- 规则源文件在 [`data/services/`](../../data/services/)，每周自动刷新 ASN 对应的 IP 段。
