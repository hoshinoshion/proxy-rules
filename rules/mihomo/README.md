<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# mihomo (Clash Meta) 规则

每个规则目录下最多有三个文件，按需选择：

| 文件 | rule-provider behavior | 内容 |
| --- | --- | --- |
| `<规则>.yaml` | `classical` | 全部规则类型（推荐，最完整） |
| `<规则>_domain.txt` | `domain` | 仅域名，匹配最快，但不含关键词规则 |
| `<规则>_ipcidr.txt` | `ipcidr` | 仅 IP 段，规则有 IP 时才提供 |

共 6 个规则。点击名称进入规则目录查看说明、订阅链接和配置示例。

## 流媒体

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Netflix](./netflix/) | Netflix 网页、客户端、API 与 Open Connect 视频 CDN | 55 | [netflix.yaml](./netflix/netflix.yaml) · [netflix_domain.txt](./netflix/netflix_domain.txt) · [netflix_ipcidr.txt](./netflix/netflix_ipcidr.txt) |

## 音乐

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Spotify](./spotify/) | Spotify 网页、客户端、API 与音频 CDN | 33 | [spotify.yaml](./spotify/spotify.yaml) · [spotify_domain.txt](./spotify/spotify_domain.txt) |

## 社交

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Meta](./meta/)（合集） | Meta 全家桶合集：Facebook、Messenger、Instagram、WhatsApp、Threads、Meta AI、Quest（Oculus）与 Meta 自有 IP 段 | 190 | [meta.yaml](./meta/meta.yaml) · [meta_domain.txt](./meta/meta_domain.txt) · [meta_ipcidr.txt](./meta/meta_ipcidr.txt) |
| [Facebook](./facebook/) | Facebook 与 Messenger 的网页、客户端、API 与图片视频 CDN | 26 | [facebook.yaml](./facebook/facebook.yaml) · [facebook_domain.txt](./facebook/facebook_domain.txt) |
| [Instagram](./instagram/) | Instagram 网页、客户端、API 与图片视频 CDN | 14 | [instagram.yaml](./instagram/instagram.yaml) · [instagram_domain.txt](./instagram/instagram_domain.txt) |
| [WhatsApp](./whatsapp/) | WhatsApp 消息、通话、媒体文件与网页版 | 10 | [whatsapp.yaml](./whatsapp/whatsapp.yaml) · [whatsapp_domain.txt](./whatsapp/whatsapp_domain.txt) |

## 说明

- 所有 IP 规则都带 `no-resolve`，不会为了匹配 IP 而触发 DNS 解析。
- 标注「合集」的规则包含其他规则的全部内容，二者选其一即可，不必重复添加。
- 规则源文件在 [`data/services/`](../../data/services/)，每周自动刷新 ASN 对应的 IP 段。
