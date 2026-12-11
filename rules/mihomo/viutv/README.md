<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# ViuTV

香港电视台 ViuTV（香港电视娱乐 HKTVE，电讯盈科旗下）网页与 App 的直播、点播

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://viu.tv |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/viutv.txt`](../../../data/services/viutv.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| PROCESS-NAME | 1 |
| **合计** | **3** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [viutv.yaml](./viutv.yaml) | classical | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/viutv/viutv.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/viutv/viutv.yaml) |
| [viutv_domain.txt](./viutv_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/viutv/viutv_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/viutv/viutv_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  viutv:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/viutv/viutv.yaml
    path: ./rules/viutv.yaml
    interval: 86400

rules:
  - RULE-SET,viutv,ViuTV
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  viutv-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/viutv/viutv_domain.txt
    path: ./rules/viutv_domain.txt
    interval: 86400

rules:
  - RULE-SET,viutv-domain,ViuTV
```

- 示例里的 `ViuTV` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **ViuTV 的网上直播和点播只允许香港 IP，请把本规则指向香港节点。**
- ViuTV 和东南亚等地的流媒体 **Viu**（`viu.com`）都属于电讯盈科集团，但不是同一个服务，账号、接口都不同，Viu 见「Viu」规则（`viu`）。不少规则仓库把两者合在一起，这里分开，方便 Viu 指向其他地区的节点。
- 直播流还会用到名字形如 `ewcdnNN.nowe.com` 的主机（v2fly 用正则匹配），`nowe.com` 是电讯盈科 Now E 的网域，有许多与 ViuTV 无关的内容，所以不收整个域名；目前没有可靠来源列出具体主机，每周审计会继续找，也欢迎发请求日志补充。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/viu)（只取 ViuTV 部分）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/ViuTV)、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/ViuTV.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（只取 ViuTV 部分，不收 AWS 区域域名）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（ViuTV 地区检测用的直播接口 `api.viu.now.com`）
- 官方网页版：[viu.tv/](https://viu.tv/)（每周审计读取网页及其脚本里引用的域名）
