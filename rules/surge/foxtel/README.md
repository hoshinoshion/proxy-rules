<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Foxtel

澳大利亚 Foxtel 集团（2025 年被 DAZN 收购）的收费电视与流媒体：Foxtel、Foxtel Go、体育流媒体 Kayo、影视流媒体 BINGE、Hubbl，以及共用的 Streamotion 平台

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.foxtel.com.au |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/foxtel.txt`](../../../data/services/foxtel.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 6 |
| **合计** | **6** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [foxtel.list](./foxtel.list) | RULE-SET | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/foxtel/foxtel.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/foxtel/foxtel.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/foxtel/foxtel.list,Foxtel
```

- 示例里的 `Foxtel` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **Foxtel、Kayo、BINGE 只允许澳大利亚 IP 观看，请把本规则指向澳大利亚节点。**
- 目前没有专门的规则仓库收录这些服务，主域名来自品牌官网和地区检测脚本；每周审计会读取 Kayo、Foxtel、BINGE、Hubbl 官网及其帮助页面继续找接口和视频 CDN 域名。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-media)（`foxtel.com`、`foxtel.com.au`）
- 社区工具：[lmc999/RegionRestrictionCheck](https://github.com/lmc999/RegionRestrictionCheck)（Kayo、BINGE 地区检测用的 `streamotion.com.au` 接口）
- 官方网页版：[kayosports.com.au/](https://kayosports.com.au/)、[www.foxtel.com.au/](https://www.foxtel.com.au/)、[binge.com.au/](https://binge.com.au/)、[hubbl.com.au/](https://hubbl.com.au/)（并顺着页面链接读帮助、支持设备等子页面）
