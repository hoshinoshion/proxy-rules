<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 蔚蓝档案 日服

Blue Archive 日服（ブルーアーカイブ，Yostar 运营）：官网、游戏服务器、资源下载、公告与 Yostar 登录 SDK

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://bluearchive.jp |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/blue-archive-jp.txt`](../../../data/services/blue-archive-jp.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 2 |
| PROCESS-NAME | 1 |
| **合计** | **4** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [blue-archive-jp.yaml](./blue-archive-jp.yaml) | classical | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/blue-archive-jp/blue-archive-jp.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/blue-archive-jp/blue-archive-jp.yaml) |
| [blue-archive-jp_domain.txt](./blue-archive-jp_domain.txt) | domain | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/blue-archive-jp/blue-archive-jp_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/blue-archive-jp/blue-archive-jp_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  blue-archive-jp:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/blue-archive-jp/blue-archive-jp.yaml
    path: ./rules/blue-archive-jp.yaml
    interval: 86400

rules:
  - RULE-SET,blue-archive-jp,蔚蓝档案 日服
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  blue-archive-jp-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/blue-archive-jp/blue-archive-jp_domain.txt
    path: ./rules/blue-archive-jp_domain.txt
    interval: 86400

rules:
  - RULE-SET,blue-archive-jp-domain,蔚蓝档案 日服
```

- 示例里的 `蔚蓝档案 日服` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 只收日服专用域名。登录用的 `jp-sdk-api.yostarplat.com` 是 Yostar 日服账号平台的公共接口，Yostar 旗下其他日服游戏也会用到；没有收 `yostarplat.com`、`yostar.co.jp` 整个域名，避免把其他 Yostar 游戏也带进来。
- 国服（`bluearchive-cn.com`）不在本规则内；国际服见「蔚蓝档案 国际服」规则，两者域名不重叠，可以分别走不同节点。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/bluearchive)
- 社区私服与资源工具抓包记录（[BanterSR/ci](https://github.com/BanterSR/ci/blob/main/BaPs/README.md)、[respectZ/blue-archive-viewer](https://github.com/respectZ/blue-archive-viewer)、[BA-SDKURL](https://github.com/BlueArchive-Translation/BA-SDKURL)、[arisu-archive/assets-dumper](https://github.com/arisu-archive/assets-dumper)）
- 专门的分流规则：[jldxnb/openclash-rules](https://github.com/jldxnb/openclash-rules/blob/main/rules/BlueArchive.list)
- 官方网页版：[bluearchive.jp/](https://bluearchive.jp/)（每周审计读取网页及其脚本里引用的域名）
