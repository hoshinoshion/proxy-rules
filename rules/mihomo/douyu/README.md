<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 斗鱼

斗鱼直播（douyu.com）：网页、App 接口、直播流与视频 CDN、图片和静态资源

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.douyu.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/douyu.txt`](../../../data/services/douyu.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 10 |
| PROCESS-NAME | 1 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [douyu.yaml](./douyu.yaml) | classical | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/douyu/douyu.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/douyu/douyu.yaml) |
| [douyu_domain.txt](./douyu_domain.txt) | domain | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/douyu/douyu_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/douyu/douyu_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  douyu:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/douyu/douyu.yaml
    path: ./rules/douyu.yaml
    interval: 86400

rules:
  - RULE-SET,douyu,斗鱼
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  douyu-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/douyu/douyu_domain.txt
    path: ./rules/douyu_domain.txt
    interval: 86400

rules:
  - RULE-SET,douyu-domain,斗鱼
```

- 示例里的 `斗鱼` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 斗鱼是国内服务，**一般设为直连**；身在海外、看直播卡顿或遇到地区限制时，把本规则指向回国节点即可。
- 直播流除了斗鱼自有的 `douyucdn.cn`、`douyucdn2.cn` 等域名，还会用到云厂商 CDN（字节跳动火山引擎、阿里云、腾讯云等）上的主机，这些第三方共用 CDN 的域名（如 `bytefcdnrd.com`）不收；直连时没有影响，走回国节点时如有卡顿可发请求日志补充具体主机。

## 数据来源

- 官方网页版：[www.douyu.com/](https://www.douyu.com/)（每周审计读取网页及其脚本里引用的域名）
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/DouYu%20International%20Holdings%20Ltd..json)（DouYu International Holdings Ltd. 实体）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/douyu)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Douyu)（人工筛选：其中的 `bytefcdnrd.com` 是字节跳动的共用 CDN，未收）
- 社区工具：[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/douyu.py)（斗鱼直播源地址：`douyucdn.cn` 下的各 CDN 线路主机）、[yt-dlp 的斗鱼提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/douyutv.py)
