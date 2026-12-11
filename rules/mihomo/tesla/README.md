<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 特斯拉

特斯拉（Tesla）国际站：官网、账号登录、Tesla App 与 Fleet API、车辆与能源产品（Powerwall、Wall Connector）的云服务

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.tesla.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/tesla.txt`](../../../data/services/tesla.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 10 |
| PROCESS-NAME | 1 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [tesla.yaml](./tesla.yaml) | classical | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tesla/tesla.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tesla/tesla.yaml) |
| [tesla_domain.txt](./tesla_domain.txt) | domain | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tesla/tesla_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tesla/tesla_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  tesla:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tesla/tesla.yaml
    path: ./rules/tesla.yaml
    interval: 86400

rules:
  - RULE-SET,tesla,特斯拉
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  tesla-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tesla/tesla_domain.txt
    path: ./rules/tesla_domain.txt
    interval: 86400

rules:
  - RULE-SET,tesla-domain,特斯拉
```

- 示例里的 `特斯拉` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **只含国际站**。中国大陆的特斯拉账号、App 接口和官网都在 `tesla.cn` 上，见「特斯拉 中国」规则，两个规则没有重叠的域名。
- 建议：中国大陆账号 → 「特斯拉 中国」直连；海外账号（如在港澳台、海外买的车，或用海外账号登录 App）→ 本规则走代理。车辆本身联网不经过手机或电脑上的代理工具，不受影响。
- `tesla.services`、`teslaenergy.services` 是车辆、充电桩和 Powerwall 连接的云端服务（如官方文档里 Wall Connector 要放行的 `*.sn.tesla.services`）。

## 数据来源

- 官方：[teslamotors/vehicle-command](https://github.com/teslamotors/vehicle-command)（Fleet API 主机名，SDK 只信任 `tesla.com`、`tesla.cn`、`teslamotors.com` 三个域名）、[Wall Connector 网络要求](https://energylibrary.tesla.com/docs/Public/Charging/WallConnector/SiteConfiguration/en-us/GUID-3892DE87-9CBE-43AF-9538-B93F0F246821.html)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tesla)（不带 `@cn` 的部分）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Tesla)
- 公司域名归属：[DuckDuckGo Tracker Radar](https://github.com/duckduckgo/tracker-radar/blob/main/entities/Tesla%20Motors.json)
