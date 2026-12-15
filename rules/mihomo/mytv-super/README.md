<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# myTV SUPER

香港 TVB 旗下的 myTV SUPER：网页、App 接口、直播与点播视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.mytvsuper.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/mytv-super.txt`](../../../data/services/mytv-super.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 2 |
| PROCESS-NAME | 1 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [mytv-super.yaml](./mytv-super.yaml) | classical | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mytv-super/mytv-super.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/mytv-super/mytv-super.yaml) |
| [mytv-super_domain.txt](./mytv-super_domain.txt) | domain | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mytv-super/mytv-super_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/mytv-super/mytv-super_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  mytv-super:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mytv-super/mytv-super.yaml
    path: ./rules/mytv-super.yaml
    interval: 86400

rules:
  - RULE-SET,mytv-super,myTV SUPER
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  mytv-super-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mytv-super/mytv-super_domain.txt
    path: ./rules/mytv-super_domain.txt
    interval: 86400

rules:
  - RULE-SET,mytv-super-domain,myTV SUPER
```

- 示例里的 `myTV SUPER` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **myTV SUPER 只允许香港 IP 观看，请把本规则指向香港节点。** 香港以外的观众请用 [TVB Anywhere](../tvb-anywhere/)。
- `tvb.com` 下有 myTV SUPER 用到的接口，同时也是 TVB 官网和新闻，也在[国际中文媒体](../news-intl-zh/)规则里；两者指向不同节点时把本规则写在前面。
- 收录了 myTV SUPER 在 Adobe Analytics、香港环球全域电讯（HGC）CDN 上的专用主机，不收这些平台本身。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/mytvsuper)、[blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/myTVSUPER)
- [SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`myTV Super`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（myTV SUPER 地区检测）
- 官方网页版：[www.mytvsuper.com/](https://www.mytvsuper.com/)
