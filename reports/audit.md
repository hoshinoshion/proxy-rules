# 规则审计报告

<!-- 本文件由 scripts/audit.py 自动生成。方法说明见 docs/audit.md -->

## 概要

- 已加入：**23** 条（多来源一致，或单一来源但已验证归属）
- 单一来源、待你决定：**13** 条
- 已删除：**6** 条（域名已不存在）
- 广告规则中上游已不再收录的条目：0 条（只报告）

## 忽略清单复查：被排除的域名下有在用的子域名

这些域名在 `data/audit/ignore.txt` 里被当作品牌保护 / 旧品牌 / 无关域名排除，但下面的子域名能解析到与根域名不同的地址，可能是功能接口（muse.ai 与 api.muse.ai 就是这种情况）。逐个确认：属于该服务就把域名从忽略清单删掉并加进规则；确认无关就在该行注释里加「子域名已复查：www、api」，以后不再提示。

- `*,freebasics.com`：account.freebasics.com（CNAME z-m.c10r.facebook.com）、api.freebasics.com（CNAME z-m.c10r.facebook.com）、beta.freebasics.com（CNAME star.c10r.facebook.com）
- `*,i.org`：assets.i.org（CNAME z-m.c10r.facebook.com）、beta.i.org（CNAME star.c10r.facebook.com）
- `*,internet.org`：cdn.internet.org（CNAME z-m.c10r.facebook.com）、chat.internet.org（CNAME z-m.c10r.facebook.com）
- `*,workplace.com`：fb.workplace.com（CNAME secure.c10r.facebook.com，来源中列出）、tpbankvn.workplace.com（CNAME secure.c10r.facebook.com，来源中列出，首页跳转到 www.meta.com）
- `hbo-max,homeboxoffice.com`：api.homeboxoffice.com（CNAME sigsci-api.hboaccess.com）、beta.homeboxoffice.com（IP 157.166.228.78）、download.homeboxoffice.com（CNAME hbob2b.vo.llnwd.net）、help.homeboxoffice.com（CNAME help1.nar.capgemini.com）
- `hbo-max,maxgo.com`：metrics.maxgo.com（CNAME hbogo.com.122.2o7.net，来源中列出）
- `google,redhotlabs.com`：api.redhotlabs.com（CNAME ghs.googlehosted.com）、www.redhotlabs.com（CNAME red-hot-games.firebaseapp.com）
- `google,deja.com`：web2.deja.com（CNAME groups.google.com，来源中列出）
- `google,markerly.com`：api.markerly.com（IP 34.28.208.133）、app.markerly.com（IP 104.197.67.28）、beta.markerly.com（IP 104.197.67.28）、dev.markerly.com（IP 104.197.67.28）
- `google,invitemedia.com`：adaptv.pixel.invitemedia.com（CNAME pixel.prod2.invitemedia.com，来源中列出，首页跳转到 www.google.com）、akamai.invitemedia.com（CNAME pixel.invitemedia.com，来源中列出，首页跳转到 www.google.com）、conversion-pixel.invitemedia.com（CNAME pixel.prod2.invitemedia.com，来源中列出，首页跳转到 www.google.com）、g-pixel.invitemedia.com（CNAME pixel.prod2.invitemedia.com，来源中列出，首页跳转到 www.google.com）、pixel.invitemedia.com（CNAME pixel.prod2.invitemedia.com，来源中列出，首页跳转到 www.google.com）
- `google,anvato.net`：api.anvato.net（IP 104.21.16.1）
- `*,calendarserver.org`：static.calendarserver.org（CNAME world-gen.g.aaplimg.com）、www.calendarserver.org（CNAME world-gen.g.aaplimg.com）
- `*,foundationdb.org`：www.foundationdb.org（CNAME world-gen.g.aaplimg.com）
- `microsoft,gigjam.com`：api.gigjam.com（CNAME api-gigjam-com.b-0018.b-msedge.net）
- `microsoft,microsoft.fi`：web.microsoft.fi（CNAME aspnet4.nebula.fi）
- `microsoft,microsoft.it`：chat.microsoft.it（IP 5.39.33.20）
- `microsoft,revolutionanalytics.com`：admin.revolutionanalytics.com（IP 67.23.37.248）
- `microsoft,windowsmarketplace.com`：sdc.windowsmarketplace.com（IP 65.54.204.153，来源中列出）、beta.windowsmarketplace.com（IP 65.54.226.119）、img.windowsmarketplace.com（IP 64.4.21.177）
- `microsoft,windowsphone.com`：www.windowsphone.com（CNAME e1121.g.akamaiedge.net，来源中列出，首页跳转到 support.microsoft.com）、beta.windowsphone.com（IP 207.46.3.168）、developers.windowsphone.com（CNAME dev.windows-chinacdn.akadns.net）
- `microsoft,live.jp`：m.live.jp（CNAME bingwlstat.vo.msecnd.net）
- `microsoft,carpoint.ca`：www.carpoint.ca（CNAME redirection.prod.cms.msn.com）
- `microsoft,livevz.net`：www.livevz.net（CNAME redirection.prod.cms.msn.com）
- `microsoft,messenger.fr`：www.messenger.fr（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.at`：s.msn.at（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.be`：s.msn.be（CNAME redirection.prod.cms.msn.com）、video.msn.be（CNAME a441.g.akamai.net）
- `microsoft,msn.ca`：adtag.msn.ca（IP 206.47.72.48，来源中列出）、business.msn.ca（CNAME redirection.prod.cms.msn.com）、m.msn.ca（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.ch`：s.msn.ch（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.de`：beta.msn.de（IP 207.46.17.19）、s.msn.de（CNAME redirection.prod.cms.msn.com）、video.msn.de（IP 65.55.14.245）
- `microsoft,msn.dk`：media.msn.dk（CNAME msn.cdon.com）、s.msn.dk（CNAME reroute.microsoft.com）、video.msn.dk（CNAME a441.g.akamai.net）
- `microsoft,msn.es`：beta.msn.es（IP 207.46.17.92）、s.msn.es（CNAME redirection.prod.cms.msn.com）、video.msn.es（IP 65.55.14.245）
- `microsoft,msn.fi`：s.msn.fi（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.fr`：beta.msn.fr（IP 207.46.17.13）、dev.msn.fr（CNAME redirect.msn.co.uk）
- `microsoft,msn.gr`：www.msn.gr（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.it`：business.msn.it（CNAME redirection.prod.cms.msn.com）、chat.msn.it（IP 13.82.28.61）、video.msn.it（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.jp`：www.msn.jp（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.nl`：m.msn.nl（CNAME redirection.prod.cms.msn.com）、s.msn.nl（CNAME redirection.prod.cms.msn.com）、www.msn.nl（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.pl`：video.msn.pl（IP 65.55.14.245）、www.msn.pl（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.pt`：www.msn.pt（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.ru`：video.msn.ru（IP 65.55.14.245）、www.msn.ru（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.se`：media.msn.se（CNAME msn.cdon.com）、s.msn.se（CNAME reroute.microsoft.com）、video.msn.se（CNAME messenger.microsoft.se）
- `microsoft,msn.co.il`：business.msn.co.il（IP 13.82.28.61）、chat.msn.co.il（IP 13.82.28.61）
- `microsoft,msn.co.in`：admin.msn.co.in（IP 209.235.204.75）、apps.msn.co.in（IP 209.235.237.90）、m.msn.co.in（CNAME a-0003.a-msedge.net）
- `microsoft,msn.co.jp`：help.msn.co.jp（CNAME redirection.prod.cms.msn.com）、m.msn.co.jp（CNAME redirection.prod.cms.msn.com）、video.msn.co.jp（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.co.kr`：m.msn.co.kr（IP 125.141.236.136）、static.msn.co.kr（IP 207.46.71.21）
- `microsoft,msn.co.nz`：beta.msn.co.nz（IP 202.58.56.185）、m.msn.co.nz（IP 202.58.48.240）、video.msn.co.nz（IP 65.55.14.245）、www.msn.co.nz（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.co.uk`：help.msn.co.uk（CNAME redirection.prod.cms.msn.com）、s.msn.co.uk（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.com.au`：www.msn.com.au（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.com.br`：m.msn.com.br（CNAME redirection.prod.cms.msn.com）、video.msn.com.br（IP 65.55.14.245）
- `microsoft,msn.com.my`：s.msn.com.my（CNAME redirection.prod.cms.msn.com）、video.msn.com.my（IP 65.55.14.245）、www.msn.com.my（CNAME redirection.prod.cms.msn.com）
- `microsoft,msn.com.tw`：s.msn.com.tw（CNAME reroute.microsoft.com）、video.msn.com.tw（IP 65.55.14.245）
- `microsoft,detelefoonvanbritt.nl`：www.detelefoonvanbritt.nl（CNAME redirection.prod.cms.msn.com）
- `microsoft,digitaldemocracy.tv`：www.digitaldemocracy.tv（CNAME redirection.prod.cms.msn.com）
- `microsoft,irbi.de`：www.irbi.de（CNAME redirection.prod.cms.msn.com）
- `microsoft,liga-tippgemeinschaft.de`：www.liga-tippgemeinschaft.de（CNAME redirection.prod.cms.msn.com）
- `microsoft,securitymap.de`：www.securitymap.de（CNAME redirection.prod.cms.msn.com）
- `*,nintendoswitch.cn`：www.nintendoswitch.cn（IP 101.227.130.87）
- `*,nintendoswitch.com.cn`：api.nintendoswitch.com.cn（IP 49.51.67.46）、dev.nintendoswitch.com.cn（IP 100.113.212.57）、www.nintendoswitch.com.cn（IP 101.89.42.198）
- `discovery-plus,dplay.com`：ssa.dplay.com（CNAME dplay.com.ssl.sc.omtrdc.net，来源中列出）
- `discovery-plus,dplay.fi`：ssa.dplay.fi（CNAME dplay.fi.ssl.sc.omtrdc.net，来源中列出）
- `discovery-plus,dplay.jp`：ssa.dplay.jp（CNAME dplay.jp.ssl.sc.omtrdc.net，来源中列出）

## ABEMA

多来源收录但域名已不存在或已停放，未加入：`tv.abema`

## DAZN

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `dca-ll-livedazn-dznlivejp.s.llnwi.net`（忽略的是 `llnwi.net`；来源：sukka、v2fly）

## Discovery+

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `content-ause1-ur-discovery1.uplynk.com`（忽略的是 `uplynk.com`；来源：acl4ssr、v2fly）
- `corporate.discovery.com`（忽略的是 `discovery.com`；来源：acl4ssr、official-web、v2fly）
- `es.dplay.com`（忽略的是 `dplay.com`；来源：yt-dlp）
- `go.discovery.com`（忽略的是 `discovery.com`；来源：acl4ssr、v2fly、yt-dlp）
- `it.dplay.com`（忽略的是 `dplay.com`；来源：yt-dlp）
- `mobile-collector.newrelic.com`（忽略的是 `newrelic.com`；来源：v2fly）
- `us1-prod-direct.discoverylife.com`（忽略的是 `discoverylife.com`；来源：yt-dlp）
- `us1-prod-direct.investigationdiscovery.com`（忽略的是 `investigationdiscovery.com`；来源：yt-dlp）
- `www.discoverylife.com`（忽略的是 `discoverylife.com`；来源：yt-dlp）
- `www.discoveryplus.dk`（忽略的是 `discoveryplus.dk`；来源：yt-dlp）
- `www.dplay.dk`（忽略的是 `dplay.dk`；来源：yt-dlp）
- `www.dplay.fi`（忽略的是 `dplay.fi`；来源：yt-dlp）
- `www.dplay.jp`（忽略的是 `dplay.jp`；来源：yt-dlp）
- `www.dplay.no`（忽略的是 `dplay.no`；来源：yt-dlp）
- `www.dplay.se`（忽略的是 `dplay.se`；来源：yt-dlp）
- `www.investigationdiscovery.com`（忽略的是 `investigationdiscovery.com`；来源：yt-dlp）
- `us1-prod-direct.go.discovery.com`（忽略的是 `discovery.com`；来源：acl4ssr、v2fly、yt-dlp）

## DMM

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `api-p.videomarket.jp`（忽略的是 `videomarket.jp`；来源：v2fly）

## Dropbox

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `www.remotely-curious.com`（忽略的是 `remotely-curious.com`；来源：official-web）

## Facebook

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `suffix,fbcdn-a.akamaihd.net`（v2fly；解析正常，但无法自动确认归属）

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `about.meta.com`（忽略的是 `meta.com`；来源：official-web、v2fly）
- `accounts.meta.com`（忽略的是 `meta.com`；来源：official-web、v2fly）
- `www.meta.com`（忽略的是 `meta.com`；来源：official-web、v2fly）

## friDay 影音

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `www.fetnet.net`（忽略的是 `fetnet.net`；来源：official-web、v2fly）

## Google

多来源收录但域名已不存在或已停放，未加入：`app-measurement.net`

## Google AI

**已加入**（多个独立来源一致收录，或来自规则指定的逐站维护的站点库，括号内为来源）：

- `suffix,ai.dev`（v2fly、vpsdance）
- `suffix,stitch.google.com`（v2fly、vpsdance）
- `domain,stitch.googleapis.com`（v2fly、vpsdance）
- `domain,alkalimakersuiteapplets.pa.clients.google.com`（v2fly、vpsdance）
- `domain,alkalimakersuiteapplets.pa.clients6.google.com`（v2fly、vpsdance）

**已加入**（只有一个来源收录，但已自动验证属于该服务）：

- `domain,aisandbox-pa-webchannel.clients6.google.com`（vpsdance；IP 142.251.33.202 属于本服务 ASN）

## HBO Max

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `hbounify-prod.evergent.com`（忽略的是 `evergent.com`；来源：v2fly）
- `hbomaxdash.s.llnwi.net`（忽略的是 `llnwi.net`；来源：v2fly）

## IP 查询与检测（海外）

**已删除**（海外 Cloudflare、Google 与国内阿里、DNSPod 解析器复查均确认不存在）：

- `suffix,ifconfig.so`
- `suffix,miip.online`
- `suffix,showmyip.pro`

**DNS 异常，请人工确认**：

- `test-ipv6.fratec.net`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

## ITVX

多来源收录但域名已不存在或已停放，未加入：`vnd.itv.vod.playlist`

## JetBrains AI

**DNS 异常，请人工确认**：

- `eks.intellij.net`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

## JetBrains（中国）

**DNS 异常，请人工确认**：

- `cdn.jetbrains.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `o245151.ingest.us.sentry.io`（忽略的是 `sentry.io`；来源：official-web）

## KKTV

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `kktv-theater.kk.stream`（忽略的是 `kk.stream`；来源：acl4ssr、sukka、v2fly）

## LiTV

多来源收录但域名已不存在或已停放，未加入：`litvfreemobile-hichannel.cdn.hinet.net`

## Messenger

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `fb.workplace.com`（忽略的是 `workplace.com`；来源：official-web）

## Microsoft

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `edgeassetservice.azureedge.net`（忽略的是 `azureedge.net`；来源：acl4ssr、ddg、microsoft-official、sukka）
- `widgetcdn.azureedge.net`（忽略的是 `azureedge.net`；来源：acl4ssr、ddg、microsoft-official）
- `www.linkedin.com`（忽略的是 `linkedin.com`；来源：ddg、official-web）

## Netflix

多来源收录但域名已不存在或已停放，未加入：`netflixdnstest0.com`

## Nintendo

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `n.nintendoswitch.cn`（忽略的是 `nintendoswitch.cn`；来源：switchbrew、v2fly）

## Prime Video

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `m.media-amazon.com`（忽略的是 `media-amazon.com`；来源：official-web、sukka、v2fly）
- `static.siege-amazon.com`（忽略的是 `siege-amazon.com`；来源：v2fly）
- `video.a2z.com`（忽略的是 `a2z.com`；来源：v2fly）
- `global.wetfs.insights.video.a2z.com`（忽略的是 `a2z.com`；来源：official-web）
- `prod.service.minerva.devices.a2z.com`（忽略的是 `a2z.com`；来源：v2fly）

## Steam 游戏下载

**DNS 异常，请人工确认**：

- `content.steamchina.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除
- `steamcontent.tnkjmec.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

## Telegram

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `suffix,mbrx.app`（v2fly；解析正常，但无法自动确认归属）

## TikTok

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `domain,tiktok.tps.dv.tech`（v2fly；解析正常，但无法自动确认归属）

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `mon-sg.capcutapi.com`（忽略的是 `capcutapi.com`；来源：official-web、v2fly）
- `mon-va.capcutapi.com`（忽略的是 `capcutapi.com`；来源：official-web、v2fly）
- `mssdk-sg.capcutapi.com`（忽略的是 `capcutapi.com`；来源：official-web、v2fly）
- `mssdk-va.capcutapi.com`（忽略的是 `capcutapi.com`；来源：official-web、v2fly）

## TVB Anywhere

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `content.jwplatform.com`（忽略的是 `jwplatform.com`；来源：acl4ssr、v2fly）
- `videos-f.jwpsrv.com`（忽略的是 `jwpsrv.com`；来源：acl4ssr、v2fly）
- `edge.api.brightcove.com`（忽略的是 `brightcove.com`；来源：acl4ssr、v2fly）

## TVer

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `edge.api.brightcove.com`（忽略的是 `brightcove.com`；来源：v2fly）

## Twitch

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `twitch-ext.rootonline.de`（忽略的是 `rootonline.de`；来源：acl4ssr、v2fly）

## U-NEXT

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `oauth.wf.unext.dev`（忽略的是 `unext.dev`；来源：official-web）

## ViuTV

**DNS 异常，请人工确认**：

- `viu.now.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `ad.doubleclick.net`（忽略的是 `doubleclick.net`；来源：official-web）
- `fls.doubleclick.net`（忽略的是 `doubleclick.net`；来源：official-web）
- `g.doubleclick.net`（忽略的是 `doubleclick.net`；来源：official-web）
- `bid.g.doubleclick.net`（忽略的是 `doubleclick.net`；来源：official-web）
- `googleads.g.doubleclick.net`（忽略的是 `doubleclick.net`；来源：official-web）
- `pubads.g.doubleclick.net`（忽略的是 `doubleclick.net`；来源：official-web）
- `securepubads.g.doubleclick.net`（忽略的是 `doubleclick.net`；来源：official-web）
- `connect.securepubads.g.doubleclick.net`（忽略的是 `doubleclick.net`；来源：official-web）

## Xbox

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `login.usgovcloudapi.net`（忽略的是 `usgovcloudapi.net`；来源：official-web）
- `login.windows.net`（忽略的是 `windows.net`；来源：official-web）
- `sts.windows.net`（忽略的是 `windows.net`；来源：official-web）

## YouTube

**已加入**（多个独立来源一致收录，或来自规则指定的逐站维护的站点库，括号内为来源）：

- `domain,jnn-pa.googleapis.com`（official-web、v2fly）

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `suffix,youtube.co.nl`（v2fly；IP 142.250.73.142 属于本服务 ASN，但首页只是跳转到 www.youtube.com，可能是品牌保护域名）

## 中文 PT 站

**已加入**（多个独立来源一致收录，或来自规则指定的逐站维护的站点库，括号内为来源）：

- `suffix,pt.ourhelp.club`（pt-plugins）

多来源收录但域名已不存在或已停放，未加入：`cspt.date`、`marchcms.org`、`pt.xingyungept.cn`

**上游显示已关站**（PT-depiler 标记关站，且同一注册域名下已没有站点在用）：确认后从源文件删除；仍在用就把它加进 `data/audit/ignore.txt`

- `suffix,hdbao.cc`：PT-depiler 标记 hdbao 已关站

## 优酷

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `suffix,9xsecndns.cn`（v2fly；解析正常，但无法自动确认归属）
- `suffix,b82yxres.cn`（v2fly；根域名没有地址记录，但子域名在用：www.b82yxres.cn（CNAME cname.tb.cn））
- `suffix,gamenow.club`（v2fly；根域名没有地址记录，但子域名在用：assets.gamenow.club（IP 8.154.17.150）、s.gamenow.club（CNAME 1151280871174766.cn-shanghai.fc.aliyuncs.com））

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `aeis.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `assets.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `at.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `files.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `g.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `gw.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `hudong.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `img.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `liangcang-material.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `passport.alibaba.com`（忽略的是 `alibaba.com`；来源：official-web）
- `service.alibaba.com`（忽略的是 `alibaba.com`；来源：official-web）
- `terms.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `dev.g.alicdn.com`（忽略的是 `alicdn.com`；来源：official-web）
- `e8h2ty.tdum.alibaba.com`（忽略的是 `alibaba.com`；来源：v2fly）
- `wenyu.jubao.alibaba.com`（忽略的是 `alibaba.com`；来源：official-web）

## 公开 Tracker

**已删除**（海外 Cloudflare、Google 与国内阿里、DNSPod 解析器复查均确认不存在）：

- `domain,60-fps.org`

## 加密货币交易所与钱包

**DNS 异常，请人工确认**：

- `zklighter.elliot.ai`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

## 哔哩哔哩

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `domain,sharejoytech.com`（v2fly；解析正常，但无法自动确认归属）

## 国际外文媒体

**已删除**（海外 Cloudflare、Google 与国内阿里、DNSPod 解析器复查均确认不存在）：

- `suffix,seasidestory.tokyo`

**DNS 异常，请人工确认**：

- `zdnet.redvideo.io`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

## 外文 PT 站

**已加入**（多个独立来源一致收录，或来自规则指定的逐站维护的站点库，括号内为来源）：

- `suffix,vultu.org`（prowlarr、pt-plugins）
- `suffix,bookvault.cc`（prowlarr）
- `suffix,portail.pepetorrent.org`（prowlarr）

多来源收录但域名已不存在或已停放，未加入：`borgzelle.borg`

## 央视频 / CCTV

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `suffix,ottcn.com`（v2fly；解析正常，但无法自动确认归属）

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `www.cmgadx.com`（忽略的是 `cmgadx.com`；来源：official-web、v2fly）

## 巴哈姆特

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `gamer-cds.cdn.hinet.net`（忽略的是 `hinet.net`；来源：acl4ssr、sukka、v2fly）
- `gamer2-cds.cdn.hinet.net`（忽略的是 `hinet.net`；来源：acl4ssr、sukka、v2fly）

## 微软中国

**已删除**（海外 Cloudflare、Google 与国内阿里、DNSPod 解析器复查均确认不存在）：

- `domain,portal.partner.microsoftonline.cdnsvc.com`

## 测速（国内）

多来源收录但域名已不存在或已停放，未加入：`5g.shunicomtest.com`、`cuscspeed.169ol.com`、`mobile.shunicomtest.com`、`mycuspeed.169ol.com`、`speedtest.139play.com`、`speedtest1.sc.chinamobile.com`

## 海外流媒体

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `44wilhpljf.execute-api.ap-southeast-1.amazonaws.com`（忽略的是 `execute-api.ap-southeast-1.amazonaws.com`；来源：acl4ssr）
- `cf-images.ap-southeast-1.prod.boltdns.net`（忽略的是 `boltdns.net`；来源：acl4ssr）

## 特斯拉

**DNS 异常，请人工确认**：

- `tesla-cdn.thron.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

## 特斯拉（中国）

**DNS 异常，请人工确认**：

- `tesla-cdn.thron.cn`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

## 种子与磁力搜索站

**已加入**（多个独立来源一致收录，或来自规则指定的逐站维护的站点库，括号内为来源）：

- `suffix,97d.org`（prowlarr、pt-plugins）
- `suffix,darkfox.rocks`（prowlarr、pt-plugins）
- `suffix,oxtorrent.rocks`（prowlarr、pt-plugins）
- `suffix,sharkibox.mom`（prowlarr、pt-plugins）
- `suffix,torrentsome278.com`（prowlarr、pt-plugins）
- `suffix,torrenttip258.top`（prowlarr、pt-plugins）
- `suffix,vidlox.rocks`（prowlarr、pt-plugins）
- `suffix,wikibox.rocks`（prowlarr、pt-plugins）
- `suffix,4cgdqndp.8800594.xyz`（prowlarr、pt-plugins）
- `suffix,c17ckwm5.8800593.xyz`（prowlarr、pt-plugins）
- `suffix,lweacggi.8800592.xyz`（prowlarr、pt-plugins）
- `suffix,m4a7gbc5.8800591.xyz`（prowlarr、pt-plugins）

多来源收录但域名已不存在或已停放，未加入：`tpb.party`

## 群晖

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `domain,synodns.com`（v2fly；解析正常，但无法自动确认归属）
- `domain,d2f0395ykn6hxb.cloudfront.net`（v2fly；解析正常，但无法自动确认归属）

## 翻墙与隐私工具

**DNS 异常，请人工确认**：

- `ipfs.anonymize.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除
- `ipfs.eternum.io`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除
- `ipfs.runfission.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

## 腾讯视频

**DNS 异常，请人工确认**：

- `qqvideo.gtimg.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除
- `v.smtcdns.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

**来源明确列出、但落在忽略域名下的子域名**（上级域名被排除不代表子域名无用，请确认；无关就在忽略清单该行注释里加「子域名已复查：<前缀>」）：

- `zhiyan.tencent-cloud.net`（忽略的是 `tencent-cloud.net`；来源：official-web）
- `00713915daab0be43def5c338c02c80b.dlied1.cdntips.net`（忽略的是 `cdntips.net`；来源：v2fly）
- `17caa75e77d31e1f5a7841e0b3374569.dlied1.cdntips.net`（忽略的是 `cdntips.net`；来源：v2fly）
- `apd-pcdnvodstat.teg.tencent-cloud.net`（忽略的是 `tencent-cloud.net`；来源：v2fly）
- `ins-eeww7kom.ias.tencent-cloud.net`（忽略的是 `tencent-cloud.net`；来源：v2fly）

## 芒果TV

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `suffix,tazai.com`（v2fly；根域名没有地址记录，但子域名在用：api.tazai.com（IP 47.94.116.123）、www.tazai.com（IP 175.6.15.186））

## 虎牙

**待你决定**（只有一个来源收录，域名有效，但无法自动确认归属）：确认属于该服务就加进 `data/services/`，否则加进 `data/audit/ignore.txt`

- `suffix,peiwanlu.com`（v2fly；解析正常，但无法自动确认归属）

## 地区兜底规则（cn / intl）

| 列表 | 上次 | 本次 | 新增 | 删除 |
| --- | --- | --- | --- | --- |
| `cn` | 110106 | 109997 | 12 | 121 |
| `intl` | 26532 | 26588 | 56 | 0 |

- GFWList 收录、从 cn 去掉的：42 条
- 两边都有的同一域名：75 条 felixonmars 收录，留在 cn；3 条留在 intl
- ignore.txt 排除：cn 0 条、intl 0 条
- 丢弃的 v2fly keyword / regexp 条目：cn 3、intl 151
- 嵌套（推荐 intl 写在 cn 前）：cn 里被 intl 后缀覆盖的 82 条会走代理；intl 里位于 cn 后缀之下的 15 条靠写在前面生效

- `cn` 抽样 300 条查 DNS（阿里 / DNSPod）：查到 300 条，不存在 4 条（1.3%）：`315che.com`、`fat999.com`、`opahnet.com`、`secooart.com`
- `intl` 抽样 300 条查 DNS（Cloudflare / Google）：查到 300 条，不存在 20 条（6.7%）：`91gay.me`、`avh.world`、`avxlive.icu`、`chugokubank.co.jp`、`cyber-bay.info`、`ebayclassifiedsgroup.info`、`gaozs18.buzz`、`gfsale.com`、`kimogirl.cc`、`ku77.xyz`、`maturewomenanal.com`、`men18.net`、`okinawabank.co.jp`、`phimsexhentai.me`、`sdnice.one`、`sexwenheav.shop`、`steam.naeu.qtlglb.com`、`stin31.ru`、`syhacked.com`、`xianjian.tw`

