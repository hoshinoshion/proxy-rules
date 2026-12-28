<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# mihomo (Clash Meta) 规则

每个规则目录下的文件如下，按需选择：

| 文件 | rule-provider behavior | 内容 |
| --- | --- | --- |
| `<规则>.yaml` | `classical` | 全部规则类型（推荐，最完整） |
| `<规则>_domain.txt` | `domain` | 仅域名，匹配最快，但不含关键词规则 |
| `<规则>_ipcidr.txt` | `ipcidr` | 仅 IP 段，规则有 IP 时才提供 |
| `<规则>.mrs` | `domain` | 仅域名的二进制格式，只有「地区」分类的大型规则提供（它们不提供 classical） |
| `<规则>_domain.mrs`、`<规则>_ipcidr.mrs` | `domain`、`ipcidr` | 与对应 txt 内容相同的二进制格式，只有条目上千的规则提供 |

共 171 个规则。点击名称进入规则目录查看说明、订阅链接和配置示例。

## 广告

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [广告](./ads/) | 精简广告拦截，配合 REJECT 使用 | 71 | 2026-12-09 | [ads.yaml](./ads/ads.yaml) · [ads_domain.txt](./ads/ads_domain.txt) |

## 流媒体

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [国内流媒体](./streaming-cn/)（合集） | 国内流媒体与直播合集，建议直连 | 185 | 2026-12-15 | [streaming-cn.yaml](./streaming-cn/streaming-cn.yaml) · [streaming-cn_domain.txt](./streaming-cn/streaming-cn_domain.txt) |
| [海外流媒体](./streaming-intl/)（合集） | 海外流媒体与直播合集（含港澳台） | 662 | 2026-12-15 | [streaming-intl.yaml](./streaming-intl/streaming-intl.yaml) · [streaming-intl_domain.txt](./streaming-intl/streaming-intl_domain.txt) · [streaming-intl_ipcidr.txt](./streaming-intl/streaming-intl_ipcidr.txt) |
| [9Now](./9now/) | 澳大利亚 9Now | 4 | 2026-12-16 | [9now.yaml](./9now/9now.yaml) · [9now_domain.txt](./9now/9now_domain.txt) |
| [ABEMA](./abema/) | 日本网络电视 ABEMA | 16 | 2026-12-15 | [abema.yaml](./abema/abema.yaml) · [abema_domain.txt](./abema/abema_domain.txt) |
| [Apple TV](./apple-tv/) | Apple TV App 与网页版的播放接口 | 9 | 2026-12-10 | [apple-tv.yaml](./apple-tv/apple-tv.yaml) · [apple-tv_domain.txt](./apple-tv/apple-tv_domain.txt) |
| [BBC iPlayer](./bbc-iplayer/) | BBC iPlayer 播放接口与视频流 | 22 | 2026-12-15 | [bbc-iplayer.yaml](./bbc-iplayer/bbc-iplayer.yaml) · [bbc-iplayer_domain.txt](./bbc-iplayer/bbc-iplayer_domain.txt) |
| [Channel 4](./channel-4/) | 英国 Channel 4 流媒体 | 5 | 2026-12-15 | [channel-4.yaml](./channel-4/channel-4.yaml) · [channel-4_domain.txt](./channel-4/channel-4_domain.txt) |
| [Crunchyroll](./crunchyroll/) | 动画流媒体 Crunchyroll | 7 | 2026-12-15 | [crunchyroll.yaml](./crunchyroll/crunchyroll.yaml) · [crunchyroll_domain.txt](./crunchyroll/crunchyroll_domain.txt) |
| [DAZN](./dazn/) | 体育流媒体 DAZN | 15 | 2026-12-16 | [dazn.yaml](./dazn/dazn.yaml) · [dazn_domain.txt](./dazn/dazn_domain.txt) |
| [Discovery+](./discovery-plus/) | Discovery+ | 13 | 2026-12-16 | [discovery-plus.yaml](./discovery-plus/discovery-plus.yaml) · [discovery-plus_domain.txt](./discovery-plus/discovery-plus_domain.txt) |
| [Disney+](./disney-plus/) | Disney+ 网页、App 与视频 CDN | 11 | 2026-12-10 | [disney-plus.yaml](./disney-plus/disney-plus.yaml) · [disney-plus_domain.txt](./disney-plus/disney-plus_domain.txt) |
| [DMM](./dmm/) | DMM TV、DMM GAMES、FANZA 等 DMM 全站 | 7 | 2026-12-17 | [dmm.yaml](./dmm/dmm.yaml) · [dmm_domain.txt](./dmm/dmm_domain.txt) |
| [FOX 流媒体](./fox/) | FOX One、Fox Nation 等福克斯流媒体 | 16 | 2026-12-15 | [fox.yaml](./fox/fox.yaml) · [fox_domain.txt](./fox/fox_domain.txt) |
| [Foxtel](./foxtel/) | 澳大利亚 Foxtel、Kayo、BINGE | 6 | 2026-12-16 | [foxtel.yaml](./foxtel/foxtel.yaml) · [foxtel_domain.txt](./foxtel/foxtel_domain.txt) |
| [friDay 影音](./friday-video/) | 台湾 friDay 影音 | 1 | 2026-12-15 | [friday-video.yaml](./friday-video/friday-video.yaml) · [friday-video_domain.txt](./friday-video/friday-video_domain.txt) |
| [Globoplay](./globoplay/) | 巴西 Globoplay | 7 | 2026-12-15 | [globoplay.yaml](./globoplay/globoplay.yaml) · [globoplay_domain.txt](./globoplay/globoplay_domain.txt) |
| [Hami Video](./hami-video/) | 台湾中华电信 Hami Video | 16 | 2026-12-15 | [hami-video.yaml](./hami-video/hami-video.yaml) · [hami-video_domain.txt](./hami-video/hami-video_domain.txt) |
| [hayu](./hayu/) | 真人秀流媒体 hayu | 1 | 2026-12-16 | [hayu.yaml](./hayu/hayu.yaml) · [hayu_domain.txt](./hayu/hayu_domain.txt) |
| [HBO Max](./hbo-max/) | HBO Max（原 Max）与 HBO 官网 | 29 | 2026-12-16 | [hbo-max.yaml](./hbo-max/hbo-max.yaml) · [hbo-max_domain.txt](./hbo-max/hbo-max_domain.txt) |
| [Hulu（日本）](./hulu-jp/) | 日本 Hulu | 6 | 2026-12-10 | [hulu-jp.yaml](./hulu-jp/hulu-jp.yaml) · [hulu-jp_domain.txt](./hulu-jp/hulu-jp_domain.txt) |
| [Hulu（美国）](./hulu/) | 美国 Hulu，含 Hulu + Live TV | 14 | 2026-12-10 | [hulu.yaml](./hulu/hulu.yaml) · [hulu_domain.txt](./hulu/hulu_domain.txt) |
| [ITVX](./itvx/) | 英国 ITVX | 4 | 2026-12-16 | [itvx.yaml](./itvx/itvx.yaml) · [itvx_domain.txt](./itvx/itvx_domain.txt) |
| [KKTV](./kktv/) | 台湾 KKTV | 4 | 2026-12-16 | [kktv.yaml](./kktv/kktv.yaml) · [kktv_domain.txt](./kktv/kktv_domain.txt) |
| [LiTV](./litv/) | 台湾 LiTV、Ofiii | 11 | 2026-12-15 | [litv.yaml](./litv/litv.yaml) · [litv_domain.txt](./litv/litv_domain.txt) |
| [myTV SUPER](./mytv-super/) | 香港 TVB 的 myTV SUPER | 6 | 2026-12-15 | [mytv-super.yaml](./mytv-super/mytv-super.yaml) · [mytv-super_domain.txt](./mytv-super/mytv-super_domain.txt) |
| [Netflix](./netflix/) | Netflix 网页、客户端、API 与 Open Connect 视频 CDN | 55 | 2026-12-09 | [netflix.yaml](./netflix/netflix.yaml) · [netflix_domain.txt](./netflix/netflix_domain.txt) · [netflix_ipcidr.txt](./netflix/netflix_ipcidr.txt) |
| [NHK](./nhk/) | NHK ONE 与 NHK 官网 | 6 | 2026-12-16 | [nhk.yaml](./nhk/nhk.yaml) · [nhk_domain.txt](./nhk/nhk_domain.txt) |
| [niconico](./niconico/) | niconico 动画与生放送 | 11 | 2026-12-15 | [niconico.yaml](./niconico/niconico.yaml) · [niconico_domain.txt](./niconico/niconico_domain.txt) |
| [Now TV（香港）](./now-tv/) | 香港 Now TV、Now E | 5 | 2026-12-15 | [now-tv.yaml](./now-tv/now-tv.yaml) · [now-tv_domain.txt](./now-tv/now-tv_domain.txt) |
| [Paramount+](./paramount-plus/) | Paramount+ | 9 | 2026-12-15 | [paramount-plus.yaml](./paramount-plus/paramount-plus.yaml) · [paramount-plus_domain.txt](./paramount-plus/paramount-plus_domain.txt) |
| [Peacock](./peacock/) | 美国 Peacock | 4 | 2026-12-15 | [peacock.yaml](./peacock/peacock.yaml) · [peacock_domain.txt](./peacock/peacock_domain.txt) |
| [Pluto TV](./pluto-tv/) | 免费流媒体 Pluto TV | 4 | 2026-12-15 | [pluto-tv.yaml](./pluto-tv/pluto-tv.yaml) · [pluto-tv_domain.txt](./pluto-tv/pluto-tv_domain.txt) |
| [Prime Video](./prime-video/) | 亚马逊 Prime Video | 23 | 2026-12-10 | [prime-video.yaml](./prime-video/prime-video.yaml) · [prime-video_domain.txt](./prime-video/prime-video_domain.txt) |
| [Stan](./stan/) | 澳大利亚 Stan | 2 | 2026-12-16 | [stan.yaml](./stan/stan.yaml) · [stan_domain.txt](./stan/stan_domain.txt) |
| [Tubi](./tubi/) | 免费流媒体 Tubi | 6 | 2026-12-15 | [tubi.yaml](./tubi/tubi.yaml) · [tubi_domain.txt](./tubi/tubi_domain.txt) |
| [TVB Anywhere](./tvb-anywhere/) | TVB 海外版 TVB Anywhere、encoreTVB | 4 | 2026-12-15 | [tvb-anywhere.yaml](./tvb-anywhere/tvb-anywhere.yaml) · [tvb-anywhere_domain.txt](./tvb-anywhere/tvb-anywhere_domain.txt) |
| [TVer](./tver/) | 日本免费网络电视 TVer | 4 | 2026-12-15 | [tver.yaml](./tver/tver.yaml) · [tver_domain.txt](./tver/tver_domain.txt) |
| [U-NEXT](./u-next/) | 日本流媒体 U-NEXT | 7 | 2026-12-16 | [u-next.yaml](./u-next/u-next.yaml) · [u-next_domain.txt](./u-next/u-next_domain.txt) |
| [Viu](./viu/) | 亚洲流媒体 Viu（viu.com） | 7 | 2026-12-10 | [viu.yaml](./viu/viu.yaml) · [viu_domain.txt](./viu/viu_domain.txt) |
| [ViuTV](./viutv/) | 香港 ViuTV 直播与点播 | 4 | 2026-12-10 | [viutv.yaml](./viutv/viutv.yaml) · [viutv_domain.txt](./viutv/viutv_domain.txt) |
| [WeTV](./wetv/) | 腾讯视频海外版 WeTV | 6 | 2026-12-15 | [wetv.yaml](./wetv/wetv.yaml) · [wetv_domain.txt](./wetv/wetv_domain.txt) |
| [YouTube](./youtube/) | YouTube、YouTube Music 等，含视频 CDN | 179 | 2026-12-10 | [youtube.yaml](./youtube/youtube.yaml) · [youtube_domain.txt](./youtube/youtube_domain.txt) |
| [优酷](./youku/) | 优酷，含土豆、酷喵 | 13 | 2026-12-15 | [youku.yaml](./youku/youku.yaml) · [youku_domain.txt](./youku/youku_domain.txt) |
| [咪咕视频](./migu-video/) | 中国移动咪咕视频 | 4 | 2026-12-15 | [migu-video.yaml](./migu-video/migu-video.yaml) · [migu-video_domain.txt](./migu-video/migu-video_domain.txt) |
| [哔哩哔哩](./bilibili/) | B 站中国大陆主站，含国际版 App、漫画、猫耳FM | 57 | 2026-12-10 | [bilibili.yaml](./bilibili/bilibili.yaml) · [bilibili_domain.txt](./bilibili/bilibili_domain.txt) |
| [哔哩哔哩国际版（BStation）](./bilibili-intl/) | B 站海外版 bilibili.tv（BStation） | 9 | 2026-12-10 | [bilibili-intl.yaml](./bilibili-intl/bilibili-intl.yaml) · [bilibili-intl_domain.txt](./bilibili-intl/bilibili-intl_domain.txt) |
| [四季线上 4gTV](./4gtv/) | 台湾四季线上 4gTV | 2 | 2026-12-15 | [4gtv.yaml](./4gtv/4gtv.yaml) · [4gtv_domain.txt](./4gtv/4gtv_domain.txt) |
| [央视频 / CCTV](./cctv/) | 央视网、央视频 | 43 | 2026-12-15 | [cctv.yaml](./cctv/cctv.yaml) · [cctv_domain.txt](./cctv/cctv_domain.txt) |
| [巴哈姆特](./bahamut/) | 巴哈姆特论坛与动画疯 | 8 | 2026-12-16 | [bahamut.yaml](./bahamut/bahamut.yaml) · [bahamut_domain.txt](./bahamut/bahamut_domain.txt) |
| [有线 Fantv](./fantv/) | 香港有线 Fantv | 2 | 2026-12-16 | [fantv.yaml](./fantv/fantv.yaml) · [fantv_domain.txt](./fantv/fantv_domain.txt) |
| [爱奇艺](./iqiyi/) | 爱奇艺中国大陆版 | 19 | 2026-12-15 | [iqiyi.yaml](./iqiyi/iqiyi.yaml) · [iqiyi_domain.txt](./iqiyi/iqiyi_domain.txt) |
| [爱奇艺国际版（iQIYI）](./iqiyi-intl/) | 爱奇艺海外版 iq.com | 6 | 2026-12-15 | [iqiyi-intl.yaml](./iqiyi-intl/iqiyi-intl.yaml) · [iqiyi-intl_domain.txt](./iqiyi-intl/iqiyi-intl_domain.txt) |
| [腾讯视频](./tencent-video/) | 腾讯视频 | 12 | 2026-12-15 | [tencent-video.yaml](./tencent-video/tencent-video.yaml) · [tencent-video_domain.txt](./tencent-video/tencent-video_domain.txt) |
| [芒果TV](./mgtv/) | 芒果TV，含国际版 | 7 | 2026-12-15 | [mgtv.yaml](./mgtv/mgtv.yaml) · [mgtv_domain.txt](./mgtv/mgtv_domain.txt) |

## 直播

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [17LIVE](./17live/) | 直播平台 17LIVE | 3 | 2026-12-16 | [17live.yaml](./17live/17live.yaml) · [17live_domain.txt](./17live/17live_domain.txt) |
| [BIGO LIVE](./bigo-live/) | 直播平台 BIGO LIVE | 5 | 2026-12-15 | [bigo-live.yaml](./bigo-live/bigo-live.yaml) · [bigo-live_domain.txt](./bigo-live/bigo-live_domain.txt) |
| [CHZZK（치지직）](./chzzk/) | 韩国 Naver 直播平台 CHZZK | 11 | 2026-12-16 | [chzzk.yaml](./chzzk/chzzk.yaml) · [chzzk_domain.txt](./chzzk/chzzk_domain.txt) |
| [Kick](./kick/) | 直播平台 Kick | 2 | 2026-12-16 | [kick.yaml](./kick/kick.yaml) · [kick_domain.txt](./kick/kick_domain.txt) |
| [PandaTV（日本）](./pandatv-jp/) | PandaTV 日本站（FANZA 内） | 2 | 2026-12-17 | [pandatv-jp.yaml](./pandatv-jp/pandatv-jp.yaml) · [pandatv-jp_domain.txt](./pandatv-jp/pandatv-jp_domain.txt) |
| [PandaTV（韩国）](./pandatv/) | 韩国直播平台 PandaTV（韩国站） | 3 | 2026-12-17 | [pandatv.yaml](./pandatv/pandatv.yaml) · [pandatv_domain.txt](./pandatv/pandatv_domain.txt) |
| [SHOWROOM](./showroom/) | 日本直播平台 SHOWROOM | 3 | 2026-12-16 | [showroom.yaml](./showroom/showroom.yaml) · [showroom_domain.txt](./showroom/showroom_domain.txt) |
| [SOOP（原 AfreecaTV）](./soop/) | 韩国直播平台 SOOP（原 AfreecaTV） | 5 | 2026-12-15 | [soop.yaml](./soop/soop.yaml) · [soop_domain.txt](./soop/soop_domain.txt) |
| [TwitCasting](./twitcasting/) | 日本直播平台 TwitCasting | 2 | 2026-12-16 | [twitcasting.yaml](./twitcasting/twitcasting.yaml) · [twitcasting_domain.txt](./twitcasting/twitcasting_domain.txt) |
| [Twitch](./twitch/) | 直播平台 Twitch | 36 | 2026-12-15 | [twitch.yaml](./twitch/twitch.yaml) · [twitch_domain.txt](./twitch/twitch_domain.txt) |
| [YY 直播](./yy/) | YY 直播 | 9 | 2026-12-15 | [yy.yaml](./yy/yy.yaml) · [yy_domain.txt](./yy/yy_domain.txt) |
| [斗鱼](./douyu/) | 斗鱼直播 | 11 | 2026-12-10 | [douyu.yaml](./douyu/douyu.yaml) · [douyu_domain.txt](./douyu/douyu_domain.txt) |
| [网易 CC 直播](./cc-live/) | 网易 CC 直播 | 3 | 2026-12-15 | [cc-live.yaml](./cc-live/cc-live.yaml) · [cc-live_domain.txt](./cc-live/cc-live_domain.txt) |
| [虎牙](./huya/) | 虎牙直播 | 7 | 2026-12-16 | [huya.yaml](./huya/huya.yaml) · [huya_domain.txt](./huya/huya_domain.txt) |

## 音乐

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Apple Music](./apple-music/) | Apple Music 曲库、音频与音乐视频 | 12 | 2026-12-10 | [apple-music.yaml](./apple-music/apple-music.yaml) · [apple-music_domain.txt](./apple-music/apple-music_domain.txt) |
| [Apple Podcasts](./apple-podcasts/) | Apple 播客目录与订阅 | 2 | 2026-12-10 | [apple-podcasts.yaml](./apple-podcasts/apple-podcasts.yaml) · [apple-podcasts_domain.txt](./apple-podcasts/apple-podcasts_domain.txt) |
| [Qobuz](./qobuz/) | Qobuz 高解析度音乐 | 4 | 2026-12-10 | [qobuz.yaml](./qobuz/qobuz.yaml) · [qobuz_domain.txt](./qobuz/qobuz_domain.txt) |
| [Spotify](./spotify/) | Spotify 网页、客户端、API 与音频 CDN | 34 | 2026-12-09 | [spotify.yaml](./spotify/spotify.yaml) · [spotify_domain.txt](./spotify/spotify_domain.txt) |

## 社交

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Meta](./meta/)（合集） | Meta 全家合集，含 Meta 自有 IP 段 | 211 | 2026-12-09 | [meta.yaml](./meta/meta.yaml) · [meta_domain.txt](./meta/meta_domain.txt) · [meta_ipcidr.txt](./meta/meta_ipcidr.txt) |
| [Discord](./discord/) | Discord 网页、客户端与语音服务器 | 35 | 2026-12-09 | [discord.yaml](./discord/discord.yaml) · [discord_domain.txt](./discord/discord_domain.txt) · [discord_ipcidr.txt](./discord/discord_ipcidr.txt) |
| [Facebook](./facebook/) | Facebook，含 Messenger | 31 | 2026-12-09 | [facebook.yaml](./facebook/facebook.yaml) · [facebook_domain.txt](./facebook/facebook_domain.txt) |
| [Instagram](./instagram/) | Instagram 网页、客户端、API 与图片视频 CDN | 15 | 2026-12-09 | [instagram.yaml](./instagram/instagram.yaml) · [instagram_domain.txt](./instagram/instagram_domain.txt) |
| [Messenger](./messenger/) | Messenger 网页版、客户端与短链 | 6 | 2026-12-09 | [messenger.yaml](./messenger/messenger.yaml) · [messenger_domain.txt](./messenger/messenger_domain.txt) |
| [Meta AI](./meta-ai/) | Meta AI 助手、Muse 智能体、Vibes、Llama | 13 | 2026-12-16 | [meta-ai.yaml](./meta-ai/meta-ai.yaml) · [meta-ai_domain.txt](./meta-ai/meta-ai_domain.txt) |
| [Meta Quest](./meta-quest/) | Meta Quest 头显、商店与下载 | 7 | 2026-12-09 | [meta-quest.yaml](./meta-quest/meta-quest.yaml) · [meta-quest_domain.txt](./meta-quest/meta-quest_domain.txt) |
| [Reddit](./reddit/) | Reddit 网页与 App | 12 | 2026-12-16 | [reddit.yaml](./reddit/reddit.yaml) · [reddit_domain.txt](./reddit/reddit_domain.txt) |
| [Telegram](./telegram/) | Telegram 客户端、网页版与官方 IP 段 | 40 | 2026-12-09 | [telegram.yaml](./telegram/telegram.yaml) · [telegram_domain.txt](./telegram/telegram_domain.txt) · [telegram_ipcidr.txt](./telegram/telegram_ipcidr.txt) |
| [Threads](./threads/) | Threads 网页与客户端 | 3 | 2026-12-09 | [threads.yaml](./threads/threads.yaml) · [threads_domain.txt](./threads/threads_domain.txt) |
| [TikTok](./tiktok/) | TikTok 国际版与字节海外基础设施 | 62 | 2026-12-09 | [tiktok.yaml](./tiktok/tiktok.yaml) · [tiktok_domain.txt](./tiktok/tiktok_domain.txt) |
| [WhatsApp](./whatsapp/) | WhatsApp 消息、通话、媒体文件与网页版 | 11 | 2026-12-09 | [whatsapp.yaml](./whatsapp/whatsapp.yaml) · [whatsapp_domain.txt](./whatsapp/whatsapp_domain.txt) |
| [X（Twitter）](./x/) | X（Twitter）网页、App、API 与 CDN | 43 | 2026-12-10 | [x.yaml](./x/x.yaml) · [x_domain.txt](./x/x_domain.txt) · [x_ipcidr.txt](./x/x_ipcidr.txt) |
| [抖音](./douyin/) | 抖音中国大陆版与字节国内基础设施 | 84 | 2026-12-16 | [douyin.yaml](./douyin/douyin.yaml) · [douyin_domain.txt](./douyin/douyin_domain.txt) |

## AI

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Anthropic](./anthropic/) | Claude、Claude Code、Claude API | 30 | 2026-12-16 | [anthropic.yaml](./anthropic/anthropic.yaml) · [anthropic_domain.txt](./anthropic/anthropic_domain.txt) · [anthropic_ipcidr.txt](./anthropic/anthropic_ipcidr.txt) |
| [Apple Intelligence](./apple-intelligence/) | Apple Intelligence 私有云计算中继 | 6 | 2026-12-10 | [apple-intelligence.yaml](./apple-intelligence/apple-intelligence.yaml) · [apple-intelligence_domain.txt](./apple-intelligence/apple-intelligence_domain.txt) |
| [GitHub Copilot](./github-copilot/) | Copilot 代码补全、Chat、CLI 与编码智能体 | 10 | 2026-12-10 | [github-copilot.yaml](./github-copilot/github-copilot.yaml) · [github-copilot_domain.txt](./github-copilot/github-copilot_domain.txt) |
| [Google AI](./google-ai/) | Gemini、AI Studio、Vertex AI、NotebookLM 等 Google 全部 AI 服务 | 110 | 2026-12-10 | [google-ai.yaml](./google-ai/google-ai.yaml) · [google-ai_domain.txt](./google-ai/google-ai_domain.txt) |
| [JetBrains AI](./jetbrains-ai/) | AI Assistant、Junie 与 JetBrains Air | 10 | 2026-12-21 | [jetbrains-ai.yaml](./jetbrains-ai/jetbrains-ai.yaml) · [jetbrains-ai_domain.txt](./jetbrains-ai/jetbrains-ai_domain.txt) |
| [Microsoft Copilot](./microsoft-copilot/) | Copilot 个人版、Microsoft 365 Copilot、Designer | 13 | 2026-12-11 | [microsoft-copilot.yaml](./microsoft-copilot/microsoft-copilot.yaml) · [microsoft-copilot_domain.txt](./microsoft-copilot/microsoft-copilot_domain.txt) |
| [OpenAI](./openai/) | ChatGPT、Codex、Sora、OpenAI API | 38 | 2026-12-10 | [openai.yaml](./openai/openai.yaml) · [openai_domain.txt](./openai/openai_domain.txt) · [openai_ipcidr.txt](./openai/openai_ipcidr.txt) |
| [OpenRouter](./openrouter/) | OpenRouter 网页版与模型 API | 1 | 2026-12-10 | [openrouter.yaml](./openrouter/openrouter.yaml) · [openrouter_domain.txt](./openrouter/openrouter_domain.txt) |
| [Perplexity](./perplexity/) | Perplexity 网页版、App、Comet、Sonar API | 10 | 2026-12-16 | [perplexity.yaml](./perplexity/perplexity.yaml) · [perplexity_domain.txt](./perplexity/perplexity_domain.txt) |
| [xAI](./xai/) | Grok、xAI API 与 Grok Build（原 Cursor） | 23 | 2026-12-10 | [xai.yaml](./xai/xai.yaml) · [xai_domain.txt](./xai/xai_domain.txt) |

## 游戏

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Epic Games](./epic-games/) | Epic 商店、账号、Fortnite、虚幻引擎 | 63 | 2026-12-28 | [epic-games.yaml](./epic-games/epic-games.yaml) · [epic-games_domain.txt](./epic-games/epic-games_domain.txt) · [epic-games_ipcidr.txt](./epic-games/epic-games_ipcidr.txt) |
| [Epic Games 游戏下载](./epic-games-download/) | Epic 游戏下载（国内有节点，建议直连） | 11 | 2026-12-28 | [epic-games-download.yaml](./epic-games-download/epic-games-download.yaml) · [epic-games-download_domain.txt](./epic-games-download/epic-games-download_domain.txt) |
| [Nintendo](./nintendo/) | Nintendo 账号、Switch 网络服务、eShop | 42 | 2026-12-11 | [nintendo.yaml](./nintendo/nintendo.yaml) · [nintendo_domain.txt](./nintendo/nintendo_domain.txt) |
| [PlayStation](./playstation/) | PSN 登录、商店、PS Plus、联机 | 8 | 2026-12-11 | [playstation.yaml](./playstation/playstation.yaml) · [playstation_domain.txt](./playstation/playstation_domain.txt) |
| [PlayStation 游戏下载](./playstation-download/) | PS 游戏与系统更新下载（国内有节点，建议直连） | 8 | 2026-12-11 | [playstation-download.yaml](./playstation-download/playstation-download.yaml) · [playstation-download_domain.txt](./playstation-download/playstation-download_domain.txt) |
| [Rockstar Games](./rockstar-games/) | R 星账号、启动器、GTA Online、FiveM | 44 | 2026-12-28 | [rockstar-games.yaml](./rockstar-games/rockstar-games.yaml) · [rockstar-games_domain.txt](./rockstar-games/rockstar-games_domain.txt) · [rockstar-games_ipcidr.txt](./rockstar-games/rockstar-games_ipcidr.txt) |
| [Steam](./steam/) | Steam 商店、社区、登录与 Valve 联机 | 61 | 2026-12-11 | [steam.yaml](./steam/steam.yaml) · [steam_domain.txt](./steam/steam_domain.txt) · [steam_ipcidr.txt](./steam/steam_ipcidr.txt) |
| [Steam 游戏下载](./steam-download/) | Steam 游戏下载（国内有节点，建议直连） | 16 | 2026-12-11 | [steam-download.yaml](./steam-download/steam-download.yaml) · [steam-download_domain.txt](./steam-download/steam-download_domain.txt) |
| [Xbox](./xbox/) | Xbox 网络、商店、Game Pass、云游戏 | 13 | 2026-12-11 | [xbox.yaml](./xbox/xbox.yaml) · [xbox_domain.txt](./xbox/xbox_domain.txt) |
| [蒸汽平台](./steam-china/) | 蒸汽平台与 CS2 / Dota 2 国服 | 4 | 2026-12-11 | [steam-china.yaml](./steam-china/steam-china.yaml) · [steam-china_domain.txt](./steam-china/steam-china_domain.txt) |
| [蔚蓝档案（国际服）](./blue-archive-global/) | 蔚蓝档案国际服（Nexon） | 21 | 2026-12-16 | [blue-archive-global.yaml](./blue-archive-global/blue-archive-global.yaml) · [blue-archive-global_domain.txt](./blue-archive-global/blue-archive-global_domain.txt) |
| [蔚蓝档案（日服）](./blue-archive-jp/) | 蔚蓝档案日服（Yostar） | 4 | 2026-12-09 | [blue-archive-jp.yaml](./blue-archive-jp/blue-archive-jp.yaml) · [blue-archive-jp_domain.txt](./blue-archive-jp/blue-archive-jp_domain.txt) |

## 网盘

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [115 网盘](./115/) | 115 网盘网页版、客户端与云下载 | 15 | 2026-12-11 | [115.yaml](./115/115.yaml) · [115_domain.txt](./115/115_domain.txt) |
| [123 云盘](./123pan/) | 123 云盘网页版、客户端、下载与分享 | 17 | 2026-12-16 | [123pan.yaml](./123pan/123pan.yaml) · [123pan_domain.txt](./123pan/123pan_domain.txt) |
| [Box](./box/) | Box 网页版、客户端、上传下载与分享 | 10 | 2026-12-16 | [box.yaml](./box/box.yaml) · [box_domain.txt](./box/box_domain.txt) |
| [Dropbox](./dropbox/) | Dropbox 网页版、客户端、同步与分享 | 32 | 2026-12-16 | [dropbox.yaml](./dropbox/dropbox.yaml) · [dropbox_domain.txt](./dropbox/dropbox_domain.txt) · [dropbox_ipcidr.txt](./dropbox/dropbox_ipcidr.txt) |
| [MediaFire](./mediafire/) | MediaFire 网页版、下载与分享 | 1 | 2026-12-16 | [mediafire.yaml](./mediafire/mediafire.yaml) · [mediafire_domain.txt](./mediafire/mediafire_domain.txt) |
| [MEGA](./mega/) | MEGA 网页版、客户端、下载与分享 | 30 | 2026-12-16 | [mega.yaml](./mega/mega.yaml) · [mega_domain.txt](./mega/mega_domain.txt) · [mega_ipcidr.txt](./mega/mega_ipcidr.txt) |
| [pCloud](./pcloud/) | pCloud 网页版、客户端、下载与分享 | 2 | 2026-12-16 | [pcloud.yaml](./pcloud/pcloud.yaml) · [pcloud_domain.txt](./pcloud/pcloud_domain.txt) |
| [PikPak](./pikpak/) | PikPak 网盘网页版、App 与下载 | 12 | 2026-12-11 | [pikpak.yaml](./pikpak/pikpak.yaml) · [pikpak_domain.txt](./pikpak/pikpak_domain.txt) |
| [TeraBox](./terabox/) | TeraBox 网页版、客户端与分享链接 | 17 | 2026-12-16 | [terabox.yaml](./terabox/terabox.yaml) · [terabox_domain.txt](./terabox/terabox_domain.txt) |
| [中国移动云盘](./139-drive/) | 中国移动云盘网页版、客户端与上传下载 | 2 | 2026-12-16 | [139-drive.yaml](./139-drive/139-drive.yaml) · [139-drive_domain.txt](./139-drive/139-drive_domain.txt) |
| [天翼云盘](./ctyun-drive/) | 天翼云盘网页版、客户端与上传下载 | 2 | 2026-12-16 | [ctyun-drive.yaml](./ctyun-drive/ctyun-drive.yaml) · [ctyun-drive_domain.txt](./ctyun-drive/ctyun-drive_domain.txt) |
| [夸克网盘](./quark-drive/) | 夸克网盘网页版、客户端与上传下载 | 3 | 2026-12-16 | [quark-drive.yaml](./quark-drive/quark-drive.yaml) · [quark-drive_domain.txt](./quark-drive/quark-drive_domain.txt) |
| [百度网盘](./baidu-netdisk/) | 百度网盘网页版、客户端与上传下载 | 9 | 2026-12-16 | [baidu-netdisk.yaml](./baidu-netdisk/baidu-netdisk.yaml) · [baidu-netdisk_domain.txt](./baidu-netdisk/baidu-netdisk_domain.txt) |
| [群晖](./synology/) | 群晖国际站、账户、套件更新、QuickConnect | 5 | 2026-12-11 | [synology.yaml](./synology/synology.yaml) · [synology_domain.txt](./synology/synology_domain.txt) |
| [群晖 DDNS](./synology-ddns/) | 群晖官方 DDNS 域名（访问自己的 NAS） | 13 | 2026-12-11 | [synology-ddns.yaml](./synology-ddns/synology-ddns.yaml) · [synology-ddns_domain.txt](./synology-ddns/synology-ddns_domain.txt) |
| [群晖（中国）](./synology-cn/) | 群晖中国站、账户与 QuickConnect 中国区 | 2 | 2026-12-11 | [synology-cn.yaml](./synology-cn/synology-cn.yaml) · [synology-cn_domain.txt](./synology-cn/synology-cn_domain.txt) |
| [蓝奏云](./lanzou/) | 蓝奏云网页版、上传下载与分享链接 | 34 | 2026-12-16 | [lanzou.yaml](./lanzou/lanzou.yaml) · [lanzou_domain.txt](./lanzou/lanzou_domain.txt) |
| [铁威马](./terramaster/) | 铁威马官网、账号、系统更新、远程访问 | 8 | 2026-12-28 | [terramaster.yaml](./terramaster/terramaster.yaml) · [terramaster_domain.txt](./terramaster/terramaster_domain.txt) |
| [阿里云盘](./aliyun-drive/) | 阿里云盘网页版、客户端与上传下载 | 4 | 2026-12-16 | [aliyun-drive.yaml](./aliyun-drive/aliyun-drive.yaml) · [aliyun-drive_domain.txt](./aliyun-drive/aliyun-drive_domain.txt) |

## 下载

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [中文 PT 站](./pt-zh/) | M-Team、HDSky 等中文 PT | 168 | 2026-12-14 | [pt-zh.yaml](./pt-zh/pt-zh.yaml) · [pt-zh_domain.txt](./pt-zh/pt-zh_domain.txt) |
| [公开 Tracker](./public-tracker/) | 公开 BT Tracker 服务器 | 285 | 2026-12-14 | [public-tracker.yaml](./public-tracker/public-tracker.yaml) · [public-tracker_domain.txt](./public-tracker/public-tracker_domain.txt) |
| [外文 PT 站](./pt-intl/) | PTP、BTN、RED 等外文 PT | 379 | 2026-12-14 | [pt-intl.yaml](./pt-intl/pt-intl.yaml) · [pt-intl_domain.txt](./pt-intl/pt-intl_domain.txt) |
| [种子与磁力搜索站](./torrent-sites/) | 海盗湾、1337x、Nyaa、动漫花园等 | 150 | 2026-12-14 | [torrent-sites.yaml](./torrent-sites/torrent-sites.yaml) · [torrent-sites_domain.txt](./torrent-sites/torrent-sites_domain.txt) |
| [迅雷](./xunlei/) | 迅雷下载、迅雷云盘与迅雷旗下服务 | 41 | 2026-12-16 | [xunlei.yaml](./xunlei/xunlei.yaml) · [xunlei_domain.txt](./xunlei/xunlei_domain.txt) |

## 新闻

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [国际中文媒体](./news-intl-zh/) | 港澳台与海外中文媒体 | 344 | 2026-12-14 | [news-intl-zh.yaml](./news-intl-zh/news-intl-zh.yaml) · [news-intl-zh_domain.txt](./news-intl-zh/news-intl-zh_domain.txt) |
| [国际外文媒体](./news-intl/) | NYT、BBC、路透、彭博等外文媒体 | 1146 | 2026-12-14 | [news-intl.yaml](./news-intl/news-intl.yaml) · [news-intl_domain.txt](./news-intl/news-intl_domain.txt) · [news-intl_domain.mrs](./news-intl/news-intl_domain.mrs) |

## 金融

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [PayPal](./paypal/) | PayPal 与 Braintree 付款 | 32 | 2026-12-16 | [paypal.yaml](./paypal/paypal.yaml) · [paypal_domain.txt](./paypal/paypal_domain.txt) · [paypal_ipcidr.txt](./paypal/paypal_ipcidr.txt) |
| [加密货币交易所与钱包](./crypto/) | 币安、OKX 等交易所与常用钱包 | 210 | 2026-12-14 | [crypto.yaml](./crypto/crypto.yaml) · [crypto_domain.txt](./crypto/crypto_domain.txt) |

## 通信

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Red Pocket](./red-pocket/) | 美国运营商 Red Pocket（含 Wi-Fi Calling） | 18 | 2026-12-16 | [red-pocket.yaml](./red-pocket/red-pocket.yaml) · [red-pocket_domain.txt](./red-pocket/red-pocket_domain.txt) · [red-pocket_ipcidr.txt](./red-pocket/red-pocket_ipcidr.txt) |
| [Ultra Mobile](./ultra-mobile/) | 美国运营商 Ultra Mobile（含 Wi-Fi Calling） | 6 | 2026-12-16 | [ultra-mobile.yaml](./ultra-mobile/ultra-mobile.yaml) · [ultra-mobile_domain.txt](./ultra-mobile/ultra-mobile_domain.txt) · [ultra-mobile_ipcidr.txt](./ultra-mobile/ultra-mobile_ipcidr.txt) |

## 网络工具

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [IP 查询与检测（国内）](./ip-check-cn/) | ip138、ipw.cn 等国内 IP 查询，建议直连 | 54 | 2026-12-14 | [ip-check-cn.yaml](./ip-check-cn/ip-check-cn.yaml) · [ip-check-cn_domain.txt](./ip-check-cn/ip-check-cn_domain.txt) |
| [IP 查询与检测（海外）](./ip-check/) | ipinfo、ping0 等海外 IP 查询与检测 | 1627 | 2026-12-14 | [ip-check.yaml](./ip-check/ip-check.yaml) · [ip-check_domain.txt](./ip-check/ip-check_domain.txt) · [ip-check_domain.mrs](./ip-check/ip-check_domain.mrs) |
| [局域网](./lan/) | 私有 IP 段、本地域名、路由器管理页 | 76 | 2026-12-17 | [lan.yaml](./lan/lan.yaml) · [lan_domain.txt](./lan/lan_domain.txt) · [lan_ipcidr.txt](./lan/lan_ipcidr.txt) |
| [测速（国内）](./speedtest-cn/) | 国内测速网站，建议直连 | 47 | 2026-12-16 | [speedtest-cn.yaml](./speedtest-cn/speedtest-cn.yaml) · [speedtest-cn_domain.txt](./speedtest-cn/speedtest-cn_domain.txt) |
| [测速（海外）](./speedtest/) | Speedtest、Cloudflare 等海外测速 | 306 | 2026-12-14 | [speedtest.yaml](./speedtest/speedtest.yaml) · [speedtest_domain.txt](./speedtest/speedtest_domain.txt) |
| [翻墙与隐私工具](./anticensorship/) | Tor、各类代理客户端与 VPN 服务商官网 | 168 | 2026-12-14 | [anticensorship.yaml](./anticensorship/anticensorship.yaml) · [anticensorship_domain.txt](./anticensorship/anticensorship_domain.txt) |

## 地区

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [国内域名](./cn/) | 国内网站域名兜底，约 11 万条，建议直连 | 109995 | 2026-12-15 | [cn.mrs](./cn/cn.mrs) · [cn_domain.txt](./cn/cn_domain.txt) |
| [海外域名](./intl/) | 海外网站与被墙域名兜底，约 2.6 万条 | 26588 | 2026-12-15 | [intl.mrs](./intl/intl.mrs) · [intl_domain.txt](./intl/intl_domain.txt) |

## 其他

| 名称 | 说明 | 规则数 | 探索时间 | 文件 |
| --- | --- | --- | --- | --- |
| [Apple](./apple/)（合集） | Apple 全家合集，建议直连 | 67 | 2026-12-10 | [apple.yaml](./apple/apple.yaml) · [apple_domain.txt](./apple/apple_domain.txt) · [apple_ipcidr.txt](./apple/apple_ipcidr.txt) |
| [Google](./google/)（合集） | Google 全家合集，含 YouTube、Google AI | 1313 | 2026-12-10 | [google.yaml](./google/google.yaml) · [google_domain.txt](./google/google_domain.txt) · [google_ipcidr.txt](./google/google_ipcidr.txt) |
| [Microsoft](./microsoft/)（合集） | 微软全家合集，建议直连 | 296 | 2026-12-11 | [microsoft.yaml](./microsoft/microsoft.yaml) · [microsoft_domain.txt](./microsoft/microsoft_domain.txt) · [microsoft_ipcidr.txt](./microsoft/microsoft_ipcidr.txt) |
| [App Store](./app-store/) | App Store 商店页面与购买（不含下载） | 9 | 2026-12-10 | [app-store.yaml](./app-store/app-store.yaml) · [app-store_domain.txt](./app-store/app-store_domain.txt) |
| [Apple News](./apple-news/) | Apple News 内容与地区定位接口 | 8 | 2026-12-10 | [apple-news.yaml](./apple-news/apple-news.yaml) · [apple-news_domain.txt](./apple-news/apple-news_domain.txt) |
| [Apple 推送通知](./apple-push/) | Apple 推送通知（APNs），建议直连 | 4 | 2026-12-10 | [apple-push.yaml](./apple-push/apple-push.yaml) · [apple-push_domain.txt](./apple-push/apple-push_domain.txt) |
| [Apple 系统更新与下载](./apple-update/) | 系统更新、App 下载与开发者下载 | 44 | 2026-12-10 | [apple-update.yaml](./apple-update/apple-update.yaml) · [apple-update_domain.txt](./apple-update/apple-update_domain.txt) |
| [GitHub](./github/)（合集） | GitHub 合集，含 Copilot 与官方 IP 段 | 230 | 2026-12-10 | [github.yaml](./github/github.yaml) · [github_domain.txt](./github/github_domain.txt) · [github_ipcidr.txt](./github/github_ipcidr.txt) |
| [iCloud](./icloud/) | iCloud 同步、照片、云盘、邮件、查找 | 17 | 2026-12-10 | [icloud.yaml](./icloud/icloud.yaml) · [icloud_domain.txt](./icloud/icloud_domain.txt) |
| [JetBrains](./jetbrains/)（合集） | JetBrains 合集：账号授权、下载、插件市场、云服务，含 JetBrains AI | 34 | 2026-12-21 | [jetbrains.yaml](./jetbrains/jetbrains.yaml) · [jetbrains_domain.txt](./jetbrains/jetbrains_domain.txt) |
| [JetBrains（中国）](./jetbrains-cn/) | JetBrains 中国官网、下载节点与 AI | 2 | 2026-12-21 | [jetbrains-cn.yaml](./jetbrains-cn/jetbrains-cn.yaml) · [jetbrains-cn_domain.txt](./jetbrains-cn/jetbrains-cn_domain.txt) |
| [Microsoft 365](./microsoft-365/) | Outlook、Office、Teams、SharePoint（国际版） | 76 | 2026-12-11 | [microsoft-365.yaml](./microsoft-365/microsoft-365.yaml) · [microsoft-365_domain.txt](./microsoft-365/microsoft-365_domain.txt) · [microsoft-365_ipcidr.txt](./microsoft-365/microsoft-365_ipcidr.txt) |
| [OneDrive](./onedrive/) | OneDrive 个人版同步与分享 | 14 | 2026-12-11 | [onedrive.yaml](./onedrive/onedrive.yaml) · [onedrive_domain.txt](./onedrive/onedrive_domain.txt) |
| [Proton](./proton/) | Proton Mail、Drive、VPN、Pass 等全部服务 | 25 | 2026-12-16 | [proton.yaml](./proton/proton.yaml) · [proton_domain.txt](./proton/proton_domain.txt) · [proton_ipcidr.txt](./proton/proton_ipcidr.txt) |
| [TestFlight](./testflight/) | TestFlight 测试版分发 | 2 | 2026-12-16 | [testflight.yaml](./testflight/testflight.yaml) · [testflight_domain.txt](./testflight/testflight_domain.txt) |
| [vivo](./vivo/) | vivo / iQOO 官网、账号与系统服务（含海外） | 13 | 2026-12-11 | [vivo.yaml](./vivo/vivo.yaml) · [vivo_domain.txt](./vivo/vivo_domain.txt) |
| [Wikipedia](./wikipedia/) | 维基百科与维基媒体全部项目 | 37 | 2026-12-14 | [wikipedia.yaml](./wikipedia/wikipedia.yaml) · [wikipedia_domain.txt](./wikipedia/wikipedia_domain.txt) · [wikipedia_ipcidr.txt](./wikipedia/wikipedia_ipcidr.txt) |
| [Windows 更新与微软下载](./windows-update/) | Windows 更新、商店与游戏下载、Office 安装包 | 25 | 2026-12-11 | [windows-update.yaml](./windows-update/windows-update.yaml) · [windows-update_domain.txt](./windows-update/windows-update_domain.txt) |
| [Yandex](./yandex/) | Yandex 搜索、邮件、云盘与旗下全部服务 | 132 | 2026-12-16 | [yandex.yaml](./yandex/yandex.yaml) · [yandex_domain.txt](./yandex/yandex_domain.txt) · [yandex_ipcidr.txt](./yandex/yandex_ipcidr.txt) |
| [微软中国](./microsoft-cn/) | 必应国内版、世纪互联 Azure / Microsoft 365 | 89 | 2026-12-11 | [microsoft-cn.yaml](./microsoft-cn/microsoft-cn.yaml) · [microsoft-cn_domain.txt](./microsoft-cn/microsoft-cn_domain.txt) |
| [必应](./bing/) | 必应国际版搜索与 CDN | 11 | 2026-12-11 | [bing.yaml](./bing/bing.yaml) · [bing_domain.txt](./bing/bing_domain.txt) |
| [特斯拉](./tesla/) | 特斯拉国际站、账号与 App 接口 | 11 | 2026-12-16 | [tesla.yaml](./tesla/tesla.yaml) · [tesla_domain.txt](./tesla/tesla_domain.txt) |
| [特斯拉（中国）](./tesla-cn/) | 特斯拉中国站、账号与 App 接口 | 5 | 2026-12-09 | [tesla-cn.yaml](./tesla-cn/tesla-cn.yaml) · [tesla-cn_domain.txt](./tesla-cn/tesla-cn_domain.txt) |
| [邮件收发](./mail/) | Gmail、Outlook 等邮箱的客户端收发 | 49 | 2026-12-14 | [mail.yaml](./mail/mail.yaml) · [mail_domain.txt](./mail/mail_domain.txt) |

## 说明

- 规则从上到下匹配，先匹配先生效：局域网规则（直连）放在最前面，其次是广告规则；标注「合集」的规则包含其细分规则的全部内容，所有产品走同一策略时只写合集，想让某个产品走别的策略就把细分规则写在合集之前。Apple、Microsoft 合集建议设为 `DIRECT` 放在最后，xAI 要写在 X（Twitter）之前，详见[根目录 README「合集与细分规则」](../../README.md#合集与细分规则)。
- 「地区」分类的国内域名 `cn`、海外域名 `intl` 是十几万条的兜底规则，写在所有服务规则之后、`GEOIP,CN` 和最终规则之前，`intl` 写在 `cn` 之前；它们只提供纯域名格式，详见各自的说明。
- 所有 IP 规则都带 `no-resolve`，不会为了匹配 IP 而触发 DNS 解析。
- 「数据来源」里的「官方网页版」是每周审计会读取的网页，审计从网页及其脚本里找出引用的新域名。
- 「探索时间」是最近一次人工探索该规则（新增，或重新查找数据源与域名）的日期，不含每周自动审计的改动；时间久了可以考虑重新探索。
- 每个规则的说明里都有 GitHub 和 jsDelivr 两种订阅链接；国内网络访问 `raw.githubusercontent.com` 不稳定时用 jsDelivr（有缓存，规则更新后要晚一些才能拿到）。
- 规则源文件在 [`data/services/`](../../data/services/)，每周一自动审计（多来源对比、归属验证、DNS 存活检查）并刷新 ASN 对应的 IP 段和服务官方公布的 IP 列表，变更经人工审核后合并。
