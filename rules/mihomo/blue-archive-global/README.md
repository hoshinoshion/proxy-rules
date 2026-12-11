<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 蔚蓝档案 国际服

Blue Archive 国际服（Nexon 运营，含台港澳、韩服、泰国、北美 / 欧服等地区）：官网、游戏服务器、资源 CDN 与 Nexon 登录 / 反作弊

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://bluearchive.nexon.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/blue-archive-global.txt`](../../../data/services/blue-archive-global.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 17 |
| DOMAIN-SUFFIX | 3 |
| PROCESS-NAME | 1 |
| **合计** | **21** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [blue-archive-global.yaml](./blue-archive-global.yaml) | classical | 21 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/blue-archive-global/blue-archive-global.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/blue-archive-global/blue-archive-global.yaml) |
| [blue-archive-global_domain.txt](./blue-archive-global_domain.txt) | domain | 20 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/blue-archive-global/blue-archive-global_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/blue-archive-global/blue-archive-global_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  blue-archive-global:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/blue-archive-global/blue-archive-global.yaml
    path: ./rules/blue-archive-global.yaml
    interval: 86400

rules:
  - RULE-SET,blue-archive-global,蔚蓝档案 国际服
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  blue-archive-global-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/blue-archive-global/blue-archive-global_domain.txt
    path: ./rules/blue-archive-global_domain.txt
    interval: 86400

rules:
  - RULE-SET,blue-archive-global-domain,蔚蓝档案 国际服
```

- 示例里的 `蔚蓝档案 国际服` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 游戏服务器按地区分为 `nxm-<地区>-bagl.nexon.com`，这里逐个列出已知的地区；如果 Nexon 新开地区，会先由每周审计或请求日志补上。
- Nexon 账号登录（`signin.nexon.com`、`m-api.nexon.com`、`public.api.nexon.com` 等）、版本检查（`api-pub.nexon.com`、`api-patch.nexon.com`）、GameScale SDK 配置（`platform.gamescale.nexon.com`）、推送、日志和反作弊 NGS（`ngs.nexon.com`）是 Nexon 旗下手游共用的平台接口，其他 Nexon 游戏也会命中本规则。没有收 `nexon.com` 整个域名，因为它还包括 Nexon 韩国门户和其他游戏的官网。
- `d2vaidpni345rp.cloudfront.net` 是国际服专用的 CloudFront 分发（服务器配置与资源目录），只按完整域名匹配，不会影响其他 CloudFront 网站。
- 日服见「蔚蓝档案 日服」规则；国服（`bluearchive-cn.com`）不在本规则内。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/bluearchive)
- 社区私服与资源工具抓包记录（[BanterSR/ci](https://github.com/BanterSR/ci/blob/main/BaPs/Android_Mitmproxy.md)、[Neoexm/Shittim-Server](https://github.com/Neoexm/Shittim-Server)、[headless-bluearchive/SDK](https://github.com/headless-bluearchive/SDK)、[arisu-archive/assets-dumper](https://github.com/arisu-archive/assets-dumper)）
- Nexon 手游分流列表：[danielzmeow/configs](https://github.com/danielzmeow/configs/blob/main/ruleset-plugin/nexon-list.list)（个人配置，只作人工参考）
