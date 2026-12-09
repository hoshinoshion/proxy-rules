<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 虎牙

虎牙直播（huya.com）：网页、App 接口、直播流、图片和静态资源

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.huya.com |
| 源文件 | [`data/services/huya.txt`](../../../data/services/huya.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 1 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [huya.yaml](./huya.yaml) | classical | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/huya/huya.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/huya/huya.yaml) |
| [huya_domain.txt](./huya_domain.txt) | domain | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/huya/huya_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/huya/huya_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  huya:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/huya/huya.yaml
    path: ./rules/huya.yaml
    interval: 86400

rules:
  - RULE-SET,huya,虎牙
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  huya-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/huya/huya_domain.txt
    path: ./rules/huya_domain.txt
    interval: 86400

rules:
  - RULE-SET,huya-domain,虎牙
```

- 示例里的 `虎牙` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 虎牙是国内服务，**一般设为直连**；身在海外、看直播卡顿或遇到地区限制时，把本规则指向回国节点即可。
- 虎牙原属欢聚集团（JOYY，YY 语音），公司域名归属数据里两者合在一起；本规则只收虎牙的域名，不收 `yy.com`、`duowan.com` 等 YY / 多玩的域名，也不收虎牙的海外直播平台 Nimo TV（`nimo.tv`，面向海外用户的另一个服务）。
- 直播流的主机都在 `huya.com` 下（如 `al.flv.huya.com`、`tx.hls.huya.com`，前缀是 CDN 线路），图片和静态资源在 `msstatic.com`。

## 数据来源

- 官方网页版：[www.huya.com/](https://www.huya.com/)（每周审计读取网页及其脚本里引用的域名）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/JOYY%20Inc..json)（JOYY Inc. 实体，只取虎牙部分）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/huya)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/HuYa)
- 社区工具：[yt-dlp 的虎牙提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/huya.py)、[streamlink](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/huya.py)、[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/huya.py)（直播接口与直播源地址）
