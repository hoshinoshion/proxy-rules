<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# mihomo (Clash Meta) 规则

每个规则目录下最多有三个文件，按需选择：

| 文件 | rule-provider behavior | 内容 |
| --- | --- | --- |
| `<规则>.yaml` | `classical` | 全部规则类型（推荐，最完整） |
| `<规则>_domain.txt` | `domain` | 仅域名，匹配最快，但不含关键词规则 |
| `<规则>_ipcidr.txt` | `ipcidr` | 仅 IP 段，规则有 IP 时才提供 |

共 21 个规则。点击名称进入规则目录查看说明、订阅链接和配置示例。

## 广告

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [广告](./ads/) | 精简广告拦截：主流广告联盟、程序化广告交易平台、移动广告 SDK 与国内常见广告平台 | 71 | [ads.yaml](./ads/ads.yaml) · [ads_domain.txt](./ads/ads_domain.txt) |

## 流媒体

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Netflix](./netflix/) | Netflix 网页、客户端、API 与 Open Connect 视频 CDN | 55 | [netflix.yaml](./netflix/netflix.yaml) · [netflix_domain.txt](./netflix/netflix_domain.txt) · [netflix_ipcidr.txt](./netflix/netflix_ipcidr.txt) |
| [巴哈姆特](./bahamut/) | 巴哈姆特电玩资讯站（论坛、哈拉区、GNN 新闻）与动画疯：网页、App 接口与视频 CDN | 8 | [bahamut.yaml](./bahamut/bahamut.yaml) · [bahamut_domain.txt](./bahamut/bahamut_domain.txt) |

## 音乐

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Spotify](./spotify/) | Spotify 网页、客户端、API 与音频 CDN | 34 | [spotify.yaml](./spotify/spotify.yaml) · [spotify_domain.txt](./spotify/spotify_domain.txt) |

## 社交

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [Meta](./meta/)（合集） | Meta 全家桶合集：Facebook、Messenger、Instagram、WhatsApp、Threads、Meta AI（含 Muse）、Quest（Oculus）与 Meta 自有 IP 段 | 200 | [meta.yaml](./meta/meta.yaml) · [meta_domain.txt](./meta/meta_domain.txt) · [meta_ipcidr.txt](./meta/meta_ipcidr.txt) |
| [Discord](./discord/) | Discord 网页、客户端、API、Gateway、CDN、语音服务器与 Activities | 35 | [discord.yaml](./discord/discord.yaml) · [discord_domain.txt](./discord/discord_domain.txt) · [discord_ipcidr.txt](./discord/discord_ipcidr.txt) |
| [Facebook](./facebook/) | Facebook 网页、客户端、API 与图片视频 CDN（包含 Messenger） | 28 | [facebook.yaml](./facebook/facebook.yaml) · [facebook_domain.txt](./facebook/facebook_domain.txt) |
| [Instagram](./instagram/) | Instagram 网页、客户端、API 与图片视频 CDN | 15 | [instagram.yaml](./instagram/instagram.yaml) · [instagram_domain.txt](./instagram/instagram_domain.txt) |
| [Messenger](./messenger/) | Messenger 网页版、客户端与短链 | 5 | [messenger.yaml](./messenger/messenger.yaml) · [messenger_domain.txt](./messenger/messenger_domain.txt) |
| [Meta AI](./meta-ai/) | Meta AI 助手（含 Muse 智能体、Vibes AI 视频）、Meta AI 应用与 AI 眼镜、Llama 官网与模型下载、Muse Code / Meta Model API、AI 生成内容 CDN | 13 | [meta-ai.yaml](./meta-ai/meta-ai.yaml) · [meta-ai_domain.txt](./meta-ai/meta-ai_domain.txt) |
| [Muse](./muse/) | Meta 的个人 AI 智能体 Muse（Meta 超级智能实验室出品，Muse Spark 模型驱动）：muse.ai 网页、Muse 应用、智能体云端沙盒与 Muse 硬件接口 | 4 | [muse.yaml](./muse/muse.yaml) · [muse_domain.txt](./muse/muse_domain.txt) |
| [Quest](./quest/) | Meta Quest（原 Oculus）头显、Horizon 手机应用、商店与内容下载 | 7 | [quest.yaml](./quest/quest.yaml) · [quest_domain.txt](./quest/quest_domain.txt) |
| [Telegram](./telegram/) | Telegram 客户端、网页版、Telegraph、Fragment 等官方服务，以及 Telegram 官方公布的 IP 段 | 40 | [telegram.yaml](./telegram/telegram.yaml) · [telegram_domain.txt](./telegram/telegram_domain.txt) · [telegram_ipcidr.txt](./telegram/telegram_ipcidr.txt) |
| [Threads](./threads/) | Threads 网页与客户端 | 3 | [threads.yaml](./threads/threads.yaml) · [threads_domain.txt](./threads/threads_domain.txt) |
| [TikTok](./tiktok/) | TikTok 国际版：网页、App 接口、视频 / 图片 CDN、直播、TikTok Shop，以及 TikTok 用到的字节跳动海外基础设施 | 57 | [tiktok.yaml](./tiktok/tiktok.yaml) · [tiktok_domain.txt](./tiktok/tiktok_domain.txt) |
| [WhatsApp](./whatsapp/) | WhatsApp 消息、通话、媒体文件与网页版 | 10 | [whatsapp.yaml](./whatsapp/whatsapp.yaml) · [whatsapp_domain.txt](./whatsapp/whatsapp_domain.txt) |
| [抖音](./douyin/) | 抖音（中国大陆版）：网页、App 接口、视频 / 图片 / 直播 CDN、抖音电商与支付，含抖音火山版、汽水音乐，以及抖音用到的字节跳动国内基础设施 | 84 | [douyin.yaml](./douyin/douyin.yaml) · [douyin_domain.txt](./douyin/douyin_domain.txt) |

## 游戏

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [蔚蓝档案 国际服](./blue-archive-global/) | Blue Archive 国际服（Nexon 运营，含台港澳、韩服、泰国、北美 / 欧服等地区）：官网、游戏服务器、资源 CDN 与 Nexon 登录 / 反作弊 | 21 | [blue-archive-global.yaml](./blue-archive-global/blue-archive-global.yaml) · [blue-archive-global_domain.txt](./blue-archive-global/blue-archive-global_domain.txt) |
| [蔚蓝档案 日服](./blue-archive-jp/) | Blue Archive 日服（ブルーアーカイブ，Yostar 运营）：官网、游戏服务器、资源下载、公告与 Yostar 登录 SDK | 4 | [blue-archive-jp.yaml](./blue-archive-jp/blue-archive-jp.yaml) · [blue-archive-jp_domain.txt](./blue-archive-jp/blue-archive-jp_domain.txt) |

## 其他

| 名称 | 说明 | 规则数 | 文件 |
| --- | --- | --- | --- |
| [特斯拉](./tesla/) | 特斯拉（Tesla）国际站：官网、账号登录、Tesla App 与 Fleet API、车辆与能源产品（Powerwall、Wall Connector）的云服务 | 11 | [tesla.yaml](./tesla/tesla.yaml) · [tesla_domain.txt](./tesla/tesla_domain.txt) |
| [特斯拉 中国](./tesla-cn/) | 特斯拉中国大陆：tesla.cn 官网、中国区账号登录、Tesla App 中国区接口与 Fleet API 中国区 | 5 | [tesla-cn.yaml](./tesla-cn/tesla-cn.yaml) · [tesla-cn_domain.txt](./tesla-cn/tesla-cn_domain.txt) |

## 说明

- 规则按从上到下的顺序匹配，先匹配先生效：广告规则放在最前面；细分规则（如 Instagram）要走不同策略时写在合集（如 Meta）之前。
- 所有 IP 规则都带 `no-resolve`，不会为了匹配 IP 而触发 DNS 解析。
- 标注「合集」的规则包含其他规则的全部内容，二者选其一即可，不必重复添加。
- 每个规则目录的说明里都有 GitHub 和 jsDelivr 两种订阅链接；国内网络访问 `raw.githubusercontent.com` 不稳定时用 jsDelivr。
- 规则源文件在 [`data/services/`](../../data/services/)，每周一自动审计（多来源对比、证书透明日志、DNS 存活检查）并刷新 ASN 对应的 IP 段，变更经人工审核后合并。
