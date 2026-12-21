<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# CHZZK（치지직）

Naver 旗下的游戏直播平台 CHZZK（치지직）：网页与 App 接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://chzzk.naver.com |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/chzzk.txt`](../../../data/services/chzzk.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 10 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [chzzk.yaml](./chzzk.yaml) | classical | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/chzzk/chzzk.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/chzzk/chzzk.yaml) |
| [chzzk_domain.txt](./chzzk_domain.txt) | domain | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/chzzk/chzzk_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/chzzk/chzzk_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  chzzk:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/chzzk/chzzk.yaml
    path: ./rules/chzzk.yaml
    interval: 86400

rules:
  - RULE-SET,chzzk,CHZZK（치지직）
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  chzzk-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/chzzk/chzzk_domain.txt
    path: ./rules/chzzk_domain.txt
    interval: 86400

rules:
  - RULE-SET,chzzk-domain,CHZZK（치지직）
```

- 示例里的 `CHZZK（치지직）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- CHZZK 的直播海外也能看，**一般选延迟低的节点即可**；遇到地区限制时把本规则指向韩国节点。
- 只收 `chzzk.naver.com`、网页版配置与关注接口，以及直播聊天服务器（`*.chat.naver.com` 中 CHZZK 用到的几台）。登录、直播视频流用到的 `apis.naver.com`、`naver.com`、`pstatic.net` 等是 Naver 各服务共用的域名，不收。

## 数据来源

- 社区工具：[yt-dlp 的 CHZZK 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/chzzk.py)、[streamlink 的 CHZZK 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/chzzk.py)
- 官方网页版：[chzzk.naver.com/](https://chzzk.naver.com/)、[chzzk.naver.com/lives](https://chzzk.naver.com/lives)（并顺着页面链接读帮助、支持设备等子页面）
