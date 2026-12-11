<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# mihomo (Clash Meta) 规则

每个规则目录下最多有三个文件，按需选择：

| 文件 | rule-provider behavior | 内容 |
| --- | --- | --- |
| `<规则>.yaml` | `classical` | 全部规则类型（推荐，最完整） |
| `<规则>_domain.txt` | `domain` | 仅域名，匹配最快，但不含关键词规则 |
| `<规则>_ipcidr.txt` | `ipcidr` | 仅 IP 段，规则有 IP 时才提供 |

共 70 个规则。点击名称进入规则目录查看说明、订阅链接和配置示例。

## 广告

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [广告](./ads/) | 精简广告拦截：主流广告联盟、程序化广告交易平台、移动广告 SDK 与国内常见广告平台 | 71 | 2026-12-09 | [ads.yaml](./ads/ads.yaml) · [ads_domain.txt](./ads/ads_domain.txt) |

## 流媒体

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Apple TV](./apple-tv/) | Apple TV App 与 tv.apple.com 网页版：Apple TV（2025-10 前叫 Apple TV+）原创剧集、F1、MLS Season Pass 等体育直播、频道订阅与影片购买租借的播放接口 | 9 | 2026-12-10 | [apple-tv.yaml](./apple-tv/apple-tv.yaml) · [apple-tv_domain.txt](./apple-tv/apple-tv_domain.txt) |
| [Disney+](./disney-plus/) | Disney+ 网页、App 接口与视频 CDN（Disney Streaming / BAMTech 基础设施） | 7 | 2026-12-10 | [disney-plus.yaml](./disney-plus/disney-plus.yaml) · [disney-plus_domain.txt](./disney-plus/disney-plus_domain.txt) |
| [DMM](./dmm/) | DMM 全站：DMM TV、DMM GAMES（含 DMM GAME PLAYER）、电子书、通贩，以及 FANZA（`dmm.co.jp`）；共用 DMM 账号 | 6 | 2026-12-10 | [dmm.yaml](./dmm/dmm.yaml) · [dmm_domain.txt](./dmm/dmm_domain.txt) |
| [HBO Max](./hbo-max/) | HBO Max（2023～2025 年间叫 Max）网页、App 接口与视频 CDN，含 HBO 官网 | 28 | 2026-12-10 | [hbo-max.yaml](./hbo-max/hbo-max.yaml) · [hbo-max_domain.txt](./hbo-max/hbo-max_domain.txt) |
| [Hulu（日本）](./hulu-jp/) | 日本 Hulu（日本电视台旗下 HJ Holdings 运营）网页、App 接口与视频平台 | 6 | 2026-12-10 | [hulu-jp.yaml](./hulu-jp/hulu-jp.yaml) · [hulu-jp_domain.txt](./hulu-jp/hulu-jp_domain.txt) |
| [Hulu（美国）](./hulu/) | 美国 Hulu（迪士尼旗下）网页、App 接口、图片与视频 CDN，含 Hulu + Live TV | 11 | 2026-12-10 | [hulu.yaml](./hulu/hulu.yaml) · [hulu_domain.txt](./hulu/hulu_domain.txt) |
| [Netflix](./netflix/) | Netflix 网页、客户端、API 与 Open Connect 视频 CDN | 55 | 2026-12-09 | [netflix.yaml](./netflix/netflix.yaml) · [netflix_domain.txt](./netflix/netflix_domain.txt) · [netflix_ipcidr.txt](./netflix/netflix_ipcidr.txt) |
| [Prime Video](./prime-video/) | 亚马逊 Prime Video 网页版（primevideo.com）、App 接口与视频 CDN | 22 | 2026-12-10 | [prime-video.yaml](./prime-video/prime-video.yaml) · [prime-video_domain.txt](./prime-video/prime-video_domain.txt) |
| [Viu](./viu/) | 电讯盈科旗下的亚洲流媒体 Viu（`viu.com`，原 Vuclip）网页、App 接口与视频 CDN | 7 | 2026-12-10 | [viu.yaml](./viu/viu.yaml) · [viu_domain.txt](./viu/viu_domain.txt) |
| [ViuTV](./viutv/) | 香港电视台 ViuTV（香港电视娱乐 HKTVE，电讯盈科旗下）网页与 App 的直播、点播 | 3 | 2026-12-10 | [viutv.yaml](./viutv/viutv.yaml) · [viutv_domain.txt](./viutv/viutv_domain.txt) |
| [YouTube](./youtube/) | YouTube（含 YouTube Music、YouTube Kids、YouTube TV、YouTube Studio）网页、App 接口、图片与视频 CDN | 178 | 2026-12-10 | [youtube.yaml](./youtube/youtube.yaml) · [youtube_domain.txt](./youtube/youtube_domain.txt) |
| [哔哩哔哩](./bilibili/) | 哔哩哔哩（bilibili.com，中国大陆主站）：网页、App 接口、视频 / 图片 CDN、直播、番剧、游戏中心、会员购，含 2026 年重新面向全球推出的「bilibili 国际版」App（与主站同一套内容和服务器），以及旗下哔哩哔哩漫画、猫耳FM | 57 | 2026-12-10 | [bilibili.yaml](./bilibili/bilibili.yaml) · [bilibili_domain.txt](./bilibili/bilibili_domain.txt) |
| [哔哩哔哩国际（BStation）](./bilibili-intl/) | 哔哩哔哩的海外版 Bilibili（bilibili.tv，又称 BStation，由 Bilibili 新加坡运营）：网页、App 接口、视频 / 图片 CDN | 9 | 2026-12-10 | [bilibili-intl.yaml](./bilibili-intl/bilibili-intl.yaml) · [bilibili-intl_domain.txt](./bilibili-intl/bilibili-intl_domain.txt) |
| [巴哈姆特](./bahamut/) | 巴哈姆特电玩资讯站（论坛、哈拉区、GNN 新闻）与动画疯：网页、App 接口与视频 CDN | 8 | 2026-12-09 | [bahamut.yaml](./bahamut/bahamut.yaml) · [bahamut_domain.txt](./bahamut/bahamut_domain.txt) |
| [斗鱼](./douyu/) | 斗鱼直播（douyu.com）：网页、App 接口、直播流与视频 CDN、图片和静态资源 | 11 | 2026-12-10 | [douyu.yaml](./douyu/douyu.yaml) · [douyu_domain.txt](./douyu/douyu_domain.txt) |
| [虎牙](./huya/) | 虎牙直播（huya.com）：网页、App 接口、直播流、图片和静态资源 | 6 | 2026-12-10 | [huya.yaml](./huya/huya.yaml) · [huya_domain.txt](./huya/huya_domain.txt) |

## 音乐

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Apple Music](./apple-music/) | Apple Music（含 Apple Music Classical、Apple Music 网页版 music.apple.com、MusicKit）的曲库接口、音频与音乐视频流 | 11 | 2026-12-10 | [apple-music.yaml](./apple-music/apple-music.yaml) · [apple-music_domain.txt](./apple-music/apple-music_domain.txt) |
| [Apple Podcasts](./apple-podcasts/) | Apple 播客 App 与 podcasts.apple.com 网页版的目录、搜索与订阅接口 | 2 | 2026-12-10 | [apple-podcasts.yaml](./apple-podcasts/apple-podcasts.yaml) · [apple-podcasts_domain.txt](./apple-podcasts/apple-podcasts_domain.txt) |
| [Qobuz](./qobuz/) | 高解析度音乐流媒体与下载商店 Qobuz：网页版、App 接口与静态资源 | 3 | 2026-12-10 | [qobuz.yaml](./qobuz/qobuz.yaml) · [qobuz_domain.txt](./qobuz/qobuz_domain.txt) |
| [Spotify](./spotify/) | Spotify 网页、客户端、API 与音频 CDN | 34 | 2026-12-09 | [spotify.yaml](./spotify/spotify.yaml) · [spotify_domain.txt](./spotify/spotify_domain.txt) |

## 社交

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Meta](./meta/)（合集） | Meta 全家桶合集：Facebook、Messenger、Instagram、WhatsApp、Threads、Meta AI（含 Muse 智能体）、Quest（Oculus）与 Meta 自有 IP 段 | 211 | 2026-12-09 | [meta.yaml](./meta/meta.yaml) · [meta_domain.txt](./meta/meta_domain.txt) · [meta_ipcidr.txt](./meta/meta_ipcidr.txt) |
| [Discord](./discord/) | Discord 网页、客户端、API、Gateway、CDN、语音服务器与 Activities | 35 | 2026-12-09 | [discord.yaml](./discord/discord.yaml) · [discord_domain.txt](./discord/discord_domain.txt) · [discord_ipcidr.txt](./discord/discord_ipcidr.txt) |
| [Facebook](./facebook/) | Facebook 网页、客户端、API 与图片视频 CDN（包含 Messenger） | 29 | 2026-12-09 | [facebook.yaml](./facebook/facebook.yaml) · [facebook_domain.txt](./facebook/facebook_domain.txt) |
| [Instagram](./instagram/) | Instagram 网页、客户端、API 与图片视频 CDN | 15 | 2026-12-09 | [instagram.yaml](./instagram/instagram.yaml) · [instagram_domain.txt](./instagram/instagram_domain.txt) |
| [Messenger](./messenger/) | Messenger 网页版、客户端与短链 | 6 | 2026-12-09 | [messenger.yaml](./messenger/messenger.yaml) · [messenger_domain.txt](./messenger/messenger_domain.txt) |
| [Meta AI](./meta-ai/) | Meta AI 助手、Muse 个人 AI 智能体（muse.ai、智能体云端沙盒、Muse 硬件接口）、Vibes AI 视频、Meta AI 应用与 AI 眼镜、Llama 官网与模型下载、Muse Code / Meta Model API、AI 生成内容 CDN | 13 | 2026-12-09 | [meta-ai.yaml](./meta-ai/meta-ai.yaml) · [meta-ai_domain.txt](./meta-ai/meta-ai_domain.txt) |
| [Quest](./quest/) | Meta Quest（原 Oculus）头显、Horizon 手机应用、商店与内容下载 | 7 | 2026-12-09 | [quest.yaml](./quest/quest.yaml) · [quest_domain.txt](./quest/quest_domain.txt) |
| [Telegram](./telegram/) | Telegram 客户端、网页版、Telegraph、Fragment 等官方服务，以及 Telegram 官方公布的 IP 段 | 40 | 2026-12-09 | [telegram.yaml](./telegram/telegram.yaml) · [telegram_domain.txt](./telegram/telegram_domain.txt) · [telegram_ipcidr.txt](./telegram/telegram_ipcidr.txt) |
| [Threads](./threads/) | Threads 网页与客户端 | 3 | 2026-12-09 | [threads.yaml](./threads/threads.yaml) · [threads_domain.txt](./threads/threads_domain.txt) |
| [TikTok](./tiktok/) | TikTok 国际版：网页、App 接口、视频 / 图片 CDN、直播、TikTok Shop，以及 TikTok 用到的字节跳动海外基础设施 | 57 | 2026-12-09 | [tiktok.yaml](./tiktok/tiktok.yaml) · [tiktok_domain.txt](./tiktok/tiktok_domain.txt) |
| [WhatsApp](./whatsapp/) | WhatsApp 消息、通话、媒体文件与网页版 | 11 | 2026-12-09 | [whatsapp.yaml](./whatsapp/whatsapp.yaml) · [whatsapp_domain.txt](./whatsapp/whatsapp_domain.txt) |
| [X（Twitter）](./x/) | X（原 Twitter）网页版、App、API、图片与视频 CDN、短链接 t.co、X 里的 Grok 入口、TweetDeck（X Pro）、Periscope 旧域名，以及 X 自有的 IP 段 | 43 | 2026-12-10 | [x.yaml](./x/x.yaml) · [x_domain.txt](./x/x_domain.txt) · [x_ipcidr.txt](./x/x_ipcidr.txt) |
| [抖音](./douyin/) | 抖音（中国大陆版）：网页、App 接口、视频 / 图片 / 直播 CDN、抖音电商与支付，含抖音火山版、汽水音乐，以及抖音用到的字节跳动国内基础设施 | 84 | 2026-12-09 | [douyin.yaml](./douyin/douyin.yaml) · [douyin_domain.txt](./douyin/douyin_domain.txt) |

## AI

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Anthropic](./anthropic/) | Claude（网页版、桌面版、App、Claude Code、Cowork、Artifacts 与 MCP 应用）、Claude API 与开发者平台、Anthropic 官网，以及 Anthropic 自有的 IP 段 | 29 | 2026-12-10 | [anthropic.yaml](./anthropic/anthropic.yaml) · [anthropic_domain.txt](./anthropic/anthropic_domain.txt) · [anthropic_ipcidr.txt](./anthropic/anthropic_ipcidr.txt) |
| [Apple Intelligence](./apple-intelligence/) | Apple Intelligence 的私有云计算（Private Cloud Compute）中继入口，以及判断所在地区的定位接口 | 6 | 2026-12-10 | [apple-intelligence.yaml](./apple-intelligence/apple-intelligence.yaml) · [apple-intelligence_domain.txt](./apple-intelligence/apple-intelligence_domain.txt) |
| [GitHub Copilot](./github-copilot/) | GitHub Copilot 的代码补全、Chat、Copilot CLI、Copilot 编码智能体（云端会话）、代码引用检测与用量报告接口 | 10 | 2026-12-10 | [github-copilot.yaml](./github-copilot/github-copilot.yaml) · [github-copilot_domain.txt](./github-copilot/github-copilot_domain.txt) |
| [Google AI](./google-ai/) | Google 的全部 AI 服务：Gemini（网页版、App、Workspace 侧边栏）、Gemini API 与 Google AI Studio、Vertex AI、Gemini Enterprise、Gemini Code Assist / Gemini CLI、NotebookLM、Antigravity、Jules、Firebase Studio、Colab、Google Labs（Flow、Whisk 等）、Opal、Stitch、Google Cloud 的 AI 接口（语音、视觉、翻译、自然语言等）、Dialogflow、Kaggle、TensorFlow 与 Google DeepMind / Google Research | 97 | 2026-12-10 | [google-ai.yaml](./google-ai/google-ai.yaml) · [google-ai_domain.txt](./google-ai/google-ai_domain.txt) |
| [Microsoft Copilot](./microsoft-copilot/) | 微软 Copilot（个人版网页、App、Windows 与 Edge 里的 Copilot，含 Copilot Vision、语音、图像生成），以及 Microsoft 365 Copilot、Copilot Studio、Security Copilot 和 Microsoft Designer | 13 | 2026-12-11 | [microsoft-copilot.yaml](./microsoft-copilot/microsoft-copilot.yaml) · [microsoft-copilot_domain.txt](./microsoft-copilot/microsoft-copilot_domain.txt) |
| [OpenAI](./openai/) | ChatGPT（网页版、App、桌面版、语音、Atlas 浏览器的 ChatGPT 功能）、Codex、Sora、OpenAI API 与开发者平台、Prism，以及 OpenAI 自有的 IP 段 | 33 | 2026-12-10 | [openai.yaml](./openai/openai.yaml) · [openai_domain.txt](./openai/openai_domain.txt) · [openai_ipcidr.txt](./openai/openai_ipcidr.txt) |
| [OpenRouter](./openrouter/) | OpenRouter 网页版、聊天室、模型 API（openrouter.ai/api）与登录 | 1 | 2026-12-10 | [openrouter.yaml](./openrouter/openrouter.yaml) · [openrouter_domain.txt](./openrouter/openrouter_domain.txt) |
| [Perplexity](./perplexity/) | Perplexity 网页版、App、桌面版、Comet 浏览器的 Perplexity 功能、Perplexity Computer、Sonar API（api.perplexity.ai）与文件上传 / 图片 CDN | 8 | 2026-12-10 | [perplexity.yaml](./perplexity/perplexity.yaml) · [perplexity_domain.txt](./perplexity/perplexity_domain.txt) |
| [xAI](./xai/) | Grok 网页版与 App（grok.com）、Grok Imagine、Grokipedia、Grok Build（原 Cursor：编辑器 / Agents Window、终端版、Cursor CLI、Cloud Agents 与 Grok Bot 的云端电脑）、xAI API 与开发者控制台（api.x.ai、console.x.ai）、SpaceXAI 账号登录、xAI 官网与文档 | 21 | 2026-12-10 | [xai.yaml](./xai/xai.yaml) · [xai_domain.txt](./xai/xai_domain.txt) |

## 游戏

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Xbox](./xbox/) | Xbox 网络（Xbox Live）：登录、好友与成就、多人联机服务、Xbox 商店、Game Pass、Xbox 云游戏、Xbox App 与 Xbox 官网 | 12 | 2026-12-11 | [xbox.yaml](./xbox/xbox.yaml) · [xbox_domain.txt](./xbox/xbox_domain.txt) |
| [蔚蓝档案 国际服](./blue-archive-global/) | Blue Archive 国际服（Nexon 运营，含台港澳、韩服、泰国、北美 / 欧服等地区）：官网、游戏服务器、资源 CDN 与 Nexon 登录 / 反作弊 | 21 | 2026-12-09 | [blue-archive-global.yaml](./blue-archive-global/blue-archive-global.yaml) · [blue-archive-global_domain.txt](./blue-archive-global/blue-archive-global_domain.txt) |
| [蔚蓝档案 日服](./blue-archive-jp/) | Blue Archive 日服（ブルーアーカイブ，Yostar 运营）：官网、游戏服务器、资源下载、公告与 Yostar 登录 SDK | 4 | 2026-12-09 | [blue-archive-jp.yaml](./blue-archive-jp/blue-archive-jp.yaml) · [blue-archive-jp_domain.txt](./blue-archive-jp/blue-archive-jp_domain.txt) |

## 网盘

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [115 网盘](./115/) | 115 网盘（115 生活）：网页版、客户端接口、上传下载、云下载（离线下载）、视频转码播放与 115 开放平台 | 15 | 2026-12-11 | [115.yaml](./115/115.yaml) · [115_domain.txt](./115/115_domain.txt) |
| [PikPak](./pikpak/) | PikPak 网盘：网页版、App 与客户端接口、分享链接、离线下载与文件下载、缩略图和静态资源 | 9 | 2026-12-11 | [pikpak.yaml](./pikpak/pikpak.yaml) · [pikpak_domain.txt](./pikpak/pikpak_domain.txt) |
| [群晖 DDNS](./synology-ddns/) | 群晖官方 DDNS 服务的域名（synology.me、myds.me、diskstation.me 等），用来访问你自己的群晖 NAS | 13 | 2026-12-11 | [synology-ddns.yaml](./synology-ddns/synology-ddns.yaml) · [synology-ddns_domain.txt](./synology-ddns/synology-ddns_domain.txt) |
| [群晖 Synology](./synology/) | 群晖国际站：官网与帮助中心、Synology 账户、套件与 DSM 系统更新下载、QuickConnect 中继、C2 云服务、文件分享链接 | 5 | 2026-12-11 | [synology.yaml](./synology/synology.yaml) · [synology_domain.txt](./synology/synology_domain.txt) |
| [群晖 中国](./synology-cn/) | 群晖中国（中国大陆版）：synology.cn 官网与群晖中国账户、中国区套件与系统更新、QuickConnect 中国区中继 | 2 | 2026-12-11 | [synology-cn.yaml](./synology-cn/synology-cn.yaml) · [synology-cn_domain.txt](./synology-cn/synology-cn_domain.txt) |

## 其他

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Apple](./apple/)（合集） | Apple 全家合集：Apple 账号、官网与在线商店、iCloud、系统更新与 App 下载、推送通知、App Store、Apple Music、Apple TV、Apple Podcasts、Apple News、Apple Intelligence、TestFlight、地图、Siri、天气、证书验证、开发者服务、Shazam、Beats，以及 Apple 官方公布的自有 IP 段 | 66 | 2026-12-10 | [apple.yaml](./apple/apple.yaml) · [apple_domain.txt](./apple/apple_domain.txt) · [apple_ipcidr.txt](./apple/apple_ipcidr.txt) |
| [Google](./google/)（合集） | Google 全家合集：搜索、账号、Gmail、Drive / Docs、Maps、Play、Chrome / Android、Meet、Blogger、Google Cloud / Firebase、开发者平台等，含 YouTube、Google AI（Gemini 等）与 Google 官方公布的自有 IP 段 | 1310 | 2026-12-10 | [google.yaml](./google/google.yaml) · [google_domain.txt](./google/google_domain.txt) · [google_ipcidr.txt](./google/google_ipcidr.txt) |
| [Microsoft](./microsoft/)（合集） | 微软全家合集：微软账号与 Entra ID 登录、微软官网与商店、Windows 系统服务（激活、时间、联网检测、小组件、聚焦）、Edge、MSN、Azure 门户与管理接口、开发者服务（Learn、Visual Studio、VS Code、.NET）、Power Platform 与 Dynamics 365、证书验证，含 Microsoft Copilot、必应、Microsoft 365、OneDrive、Xbox、Windows 更新与微软下载、微软中国 | 295 | 2026-12-11 | [microsoft.yaml](./microsoft/microsoft.yaml) · [microsoft_domain.txt](./microsoft/microsoft_domain.txt) · [microsoft_ipcidr.txt](./microsoft/microsoft_ipcidr.txt) |
| [App Store](./app-store/) | App Store 的商店页面、搜索、购买与 apps.apple.com 网页版（不含 App 下载） | 9 | 2026-12-10 | [app-store.yaml](./app-store/app-store.yaml) · [app-store_domain.txt](./app-store/app-store_domain.txt) |
| [Apple News](./apple-news/) | Apple News（含 Apple News+、apple.news 分享链接）的内容、搜索与统计接口，以及判断所在地区的定位接口 | 8 | 2026-12-10 | [apple-news.yaml](./apple-news/apple-news.yaml) · [apple-news_domain.txt](./apple-news/apple-news_domain.txt) |
| [Apple 推送通知](./apple-push/) | Apple 推送通知服务（APNs）：所有 App 的通知、iMessage / FaceTime 来电提醒、设备管理（MDM）指令 | 4 | 2026-12-10 | [apple-push.yaml](./apple-push/apple-push.yaml) · [apple-push_domain.txt](./apple-push/apple-push_domain.txt) |
| [Apple 系统更新与下载](./apple-update/) | iOS / iPadOS / macOS 等系统更新、恢复与激活，App Store 的 App 下载，内容缓存、测试版、诊断与开发者下载 | 44 | 2026-12-10 | [apple-update.yaml](./apple-update/apple-update.yaml) · [apple-update_domain.txt](./apple-update/apple-update_domain.txt) |
| [GitHub](./github/)（合集） | GitHub 合集：网页、API、git（HTTPS 与 SSH）、raw / 头像 / Release 下载、GitHub Pages、Gist、Codespaces、Packages（ghcr.io）、Actions 日志与产物、GitHub Desktop、github.dev，含 GitHub Copilot 与 GitHub 官方公布的服务 IP 段 | 224 | 2026-12-10 | [github.yaml](./github/github.yaml) · [github_domain.txt](./github/github_domain.txt) · [github_ipcidr.txt](./github/github_ipcidr.txt) |
| [iCloud](./icloud/) | iCloud（含国区云上贵州运营的 iCloud）：同步、照片、云盘、备份、邮件、查找、CloudKit、iWork 协作与 iCloud 专用代理（Private Relay） | 16 | 2026-12-10 | [icloud.yaml](./icloud/icloud.yaml) · [icloud_domain.txt](./icloud/icloud_domain.txt) |
| [Microsoft 365](./microsoft-365/) | Microsoft 365（国际版，含个人版与家庭版）：Outlook / Hotmail 邮箱、Word / Excel / PowerPoint 网页版与客户端联网功能、OneNote、Teams（含免费版）、SharePoint 与 OneDrive 商业版、Loop、Sway、To Do、Viva Engage（Yammer），以及微软官方公布的 Exchange、Teams、SharePoint IP 段 | 75 | 2026-12-11 | [microsoft-365.yaml](./microsoft-365/microsoft-365.yaml) · [microsoft-365_domain.txt](./microsoft-365/microsoft-365_domain.txt) · [microsoft-365_ipcidr.txt](./microsoft-365/microsoft-365_ipcidr.txt) |
| [OneDrive](./onedrive/) | OneDrive 个人版：网页版、Windows / Mac / 手机客户端的同步与上传下载、分享链接（1drv.ms）、照片 | 14 | 2026-12-11 | [onedrive.yaml](./onedrive/onedrive.yaml) · [onedrive_domain.txt](./onedrive/onedrive_domain.txt) |
| [PayPal](./paypal/) | PayPal：网页版与 App、登录与付款、商户结账按钮与接口（含 Braintree）、PayPal.Me 收款链接、帮助与社区，以及 PayPal 自有 IP 段 | 33 | 2026-12-11 | [paypal.yaml](./paypal/paypal.yaml) · [paypal_domain.txt](./paypal/paypal_domain.txt) · [paypal_ipcidr.txt](./paypal/paypal_ipcidr.txt) |
| [TestFlight](./testflight/) | TestFlight（App 测试版分发）的邀请页、测试版列表与反馈接口 | 2 | 2026-12-10 | [testflight.yaml](./testflight/testflight.yaml) · [testflight_domain.txt](./testflight/testflight_domain.txt) |
| [vivo](./vivo/) | vivo 与 iQOO：官网与商城、vivo 账号、云服务、应用商店、系统更新、推送、蓝心大模型 / BlueOS，以及海外版服务（vivoglobal.com） | 11 | 2026-12-11 | [vivo.yaml](./vivo/vivo.yaml) · [vivo_domain.txt](./vivo/vivo_domain.txt) |
| [Windows 更新与微软下载](./windows-update/) | Windows 更新、驱动与 Defender 病毒库更新，传递优化（Delivery Optimization），微软商店与 Xbox 的 App / 游戏下载，Office 安装与更新，Edge 更新，微软下载中心、Windows 镜像、Surface 驱动和 Visual Studio / VS Code 安装包 | 25 | 2026-12-11 | [windows-update.yaml](./windows-update/windows-update.yaml) · [windows-update_domain.txt](./windows-update/windows-update_domain.txt) |
| [微软中国](./microsoft-cn/) | 只在中国大陆使用的微软服务：必应国内版（含必应地图、必应词典），世纪互联运营的 Azure、Microsoft 365（Outlook、SharePoint、Teams）、Power BI、Dynamics 365，以及微软中国官网、商城、MSN 中国与 Xbox 国行 | 90 | 2026-12-11 | [microsoft-cn.yaml](./microsoft-cn/microsoft-cn.yaml) · [microsoft-cn_domain.txt](./microsoft-cn/microsoft-cn_domain.txt) |
| [必应](./bing/) | 必应国际版（Bing）：搜索、图片、视频、新闻、词典与翻译、必应地图、Bing Image Creator、必应接口，以及必应的图片和静态资源 CDN | 11 | 2026-12-11 | [bing.yaml](./bing/bing.yaml) · [bing_domain.txt](./bing/bing_domain.txt) |
| [特斯拉](./tesla/) | 特斯拉（Tesla）国际站：官网、账号登录、Tesla App 与 Fleet API、车辆与能源产品（Powerwall、Wall Connector）的云服务 | 11 | 2026-12-09 | [tesla.yaml](./tesla/tesla.yaml) · [tesla_domain.txt](./tesla/tesla_domain.txt) |
| [特斯拉 中国](./tesla-cn/) | 特斯拉中国大陆：tesla.cn 官网、中国区账号登录、Tesla App 中国区接口与 Fleet API 中国区 | 5 | 2026-12-09 | [tesla-cn.yaml](./tesla-cn/tesla-cn.yaml) · [tesla-cn_domain.txt](./tesla-cn/tesla-cn_domain.txt) |

## 说明

- 规则按从上到下的顺序匹配，先匹配先生效：广告规则放在最前面；细分规则（如 Instagram、YouTube、GitHub Copilot）要走不同策略时写在合集（如 Meta、Google、GitHub）之前。
- 所有 IP 规则都带 `no-resolve`，不会为了匹配 IP 而触发 DNS 解析。
- 标注「合集」的规则包含其细分规则的全部内容：所有产品走同一策略时只写合集即可；想让某个产品走不同策略，就把它的细分规则写在合集之前。
- [Apple](./apple/) 合集建议设为 `DIRECT` 放在后面，需要代理的 Apple 细分规则（Apple Intelligence、Apple News、Apple TV、TestFlight 等）写在它之前，详见 Apple 规则的说明。
- [xAI](./xai/) 规则要写在 [X（Twitter）](./x/) 之前，否则 `grok.x.com` 会先被 X 规则匹配。
- 「探索时间」是最近一次人工探索该规则（新增，或重新查找数据源与域名）的日期，不含每周自动审计的改动；时间久了可以考虑重新探索。
- 每个规则目录的说明里都有 GitHub 和 jsDelivr 两种订阅链接；国内网络访问 `raw.githubusercontent.com` 不稳定时用 jsDelivr。
- 规则源文件在 [`data/services/`](../../data/services/)，每周一自动审计（多来源对比、归属验证、DNS 存活检查）并刷新 ASN 对应的 IP 段和服务官方公布的 IP 列表，变更经人工审核后合并。
