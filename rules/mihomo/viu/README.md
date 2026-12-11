<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Viu

电讯盈科旗下的亚洲流媒体 Viu（`viu.com`，原 Vuclip）网页、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.viu.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/viu.txt`](../../../data/services/viu.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 2 |
| PROCESS-NAME | 1 |
| **合计** | **7** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [viu.yaml](./viu.yaml) | classical | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/viu/viu.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/viu/viu.yaml) |
| [viu_domain.txt](./viu_domain.txt) | domain | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/viu/viu_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/viu/viu_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  viu:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/viu/viu.yaml
    path: ./rules/viu.yaml
    interval: 86400

rules:
  - RULE-SET,viu,Viu
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  viu-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/viu/viu_domain.txt
    path: ./rules/viu_domain.txt
    interval: 86400

rules:
  - RULE-SET,viu-domain,Viu
```

- 示例里的 `Viu` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **请把本规则指向你的 Viu 账号所属地区的节点**：Viu 在香港、新加坡、马来西亚、印尼、泰国、菲律宾、中东等地分区运营，按 IP 判断地区，片库各不相同，中国大陆不提供服务。看 Viu 香港就用香港节点。
- Viu 和香港电视台 **ViuTV**（`viu.tv`）不是同一个服务，ViuTV 见「ViuTV」规则（`viutv`）。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/viu)（只取 Viu 部分）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/ViuTV)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/ViuTV.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（它们把 Viu 并在 ViuTV 里，只取 Viu 部分）
- 社区工具：[yt-dlp 的 Viu 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/viu.py)（用到的接口 `api-gateway-global.viu.com`、`um.viuapi.io` 与视频 CDN）、[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Viu 地区检测）
- 官方网页版：[www.viu.com/](https://www.viu.com/)（每周审计读取网页及其脚本里引用的域名）
