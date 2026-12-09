<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Surge 规则

每个规则目录下有一个 `<规则>.list`，用 `RULE-SET` 引用，包含全部规则类型。`PROCESS-NAME` 规则只在 Surge for Mac 上生效，iOS 会忽略。

共 14 个规则。点击名称进入规则目录查看说明、订阅链接和配置示例。

## 广告

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [广告](./ads/) | 精简广告拦截：主流广告联盟、程序化广告交易平台、移动广告 SDK 与国内常见广告平台 | 71 | [ads.list](./ads/ads.list) |

## 流媒体

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Netflix](./netflix/) | Netflix 网页、客户端、API 与 Open Connect 视频 CDN | 55 | [netflix.list](./netflix/netflix.list) |

## 音乐

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Spotify](./spotify/) | Spotify 网页、客户端、API 与音频 CDN | 34 | [spotify.list](./spotify/spotify.list) |

## 社交

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Meta](./meta/)（合集） | Meta 全家桶合集：Facebook、Messenger、Instagram、WhatsApp、Threads、Meta AI（含 Muse）、Quest（Oculus）与 Meta 自有 IP 段 | 200 | [meta.list](./meta/meta.list) |
| [Facebook](./facebook/) | Facebook 网页、客户端、API 与图片视频 CDN（包含 Messenger） | 28 | [facebook.list](./facebook/facebook.list) |
| [Instagram](./instagram/) | Instagram 网页、客户端、API 与图片视频 CDN | 15 | [instagram.list](./instagram/instagram.list) |
| [Messenger](./messenger/) | Messenger 网页版、客户端与短链 | 5 | [messenger.list](./messenger/messenger.list) |
| [Meta AI](./meta-ai/) | Meta AI 助手（含 Muse 智能体、Vibes AI 视频）、Meta AI 应用与 AI 眼镜、Llama 官网与模型下载、Muse Code / Meta Model API、AI 生成内容 CDN | 13 | [meta-ai.list](./meta-ai/meta-ai.list) |
| [Muse](./muse/) | Meta 的个人 AI 智能体 Muse（Meta 超级智能实验室出品，Muse Spark 模型驱动）：muse.ai 网页、Muse 应用、智能体云端沙盒与 Muse 硬件接口 | 4 | [muse.list](./muse/muse.list) |
| [Quest](./quest/) | Meta Quest（原 Oculus）头显、Horizon 手机应用、商店与内容下载 | 7 | [quest.list](./quest/quest.list) |
| [Threads](./threads/) | Threads 网页与客户端 | 3 | [threads.list](./threads/threads.list) |
| [WhatsApp](./whatsapp/) | WhatsApp 消息、通话、媒体文件与网页版 | 10 | [whatsapp.list](./whatsapp/whatsapp.list) |

## 游戏

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [蔚蓝档案 国际服](./blue-archive-global/) | Blue Archive 国际服（Nexon 运营，含台港澳、韩服、泰国、北美 / 欧服等地区）：官网、游戏服务器、资源 CDN 与 Nexon 登录 / 反作弊 | 21 | [blue-archive-global.list](./blue-archive-global/blue-archive-global.list) |
| [蔚蓝档案 日服](./blue-archive-jp/) | Blue Archive 日服（ブルーアーカイブ，Yostar 运营）：官网、游戏服务器、资源下载、公告与 Yostar 登录 SDK | 4 | [blue-archive-jp.list](./blue-archive-jp/blue-archive-jp.list) |

## 说明

- 规则按从上到下的顺序匹配，先匹配先生效：广告规则放在最前面；细分规则（如 Instagram）要走不同策略时写在合集（如 Meta）之前。
- 所有 IP 规则都带 `no-resolve`，不会为了匹配 IP 而触发 DNS 解析。
- 标注「合集」的规则包含其他规则的全部内容，二者选其一即可，不必重复添加。
- 每个规则目录的说明里都有 GitHub 和 jsDelivr 两种订阅链接；国内网络访问 `raw.githubusercontent.com` 不稳定时用 jsDelivr。
- 规则源文件在 [`data/services/`](../../data/services/)，每周一自动审计（多来源对比、证书透明日志、DNS 存活检查）并刷新 ASN 对应的 IP 段，变更经人工审核后合并。
