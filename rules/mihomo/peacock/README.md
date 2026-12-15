<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Peacock

NBC 环球旗下的 Peacock 网页、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.peacocktv.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/peacock.txt`](../../../data/services/peacock.txt) |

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
| [peacock.yaml](./peacock.yaml) | classical | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/peacock/peacock.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/peacock/peacock.yaml) |
| [peacock_domain.txt](./peacock_domain.txt) | domain | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/peacock/peacock_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/peacock/peacock_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  peacock:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/peacock/peacock.yaml
    path: ./rules/peacock.yaml
    interval: 86400

rules:
  - RULE-SET,peacock,Peacock
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  peacock-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/peacock/peacock_domain.txt
    path: ./rules/peacock_domain.txt
    interval: 86400

rules:
  - RULE-SET,peacock-domain,Peacock
```

- 示例里的 `Peacock` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **Peacock 只在美国提供服务，请把本规则指向美国节点。** 欧洲的 SkyShowtime 是另一个服务。
- 地区检测接口 `geolocation.digitalsvc.apps.nbcuni.com` 是 NBC 环球自己的主机，一并收录（`nbcuni.com` 也在[国际外文媒体](../news-intl/)规则里，两者指向不同节点时把本规则写在前面）；不收 Comcast 的共用视频平台 `link.theplatform.com`。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Peacock)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Peacock`）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`peacock_tv`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Peacock 地区检测）
- 官方网页版：[www.peacocktv.com/](https://www.peacocktv.com/)
