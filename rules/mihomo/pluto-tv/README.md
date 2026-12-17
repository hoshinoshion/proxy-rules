<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Pluto TV

派拉蒙旗下的免费流媒体 Pluto TV：网页、App 接口、直播频道与点播

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://pluto.tv |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/pluto-tv.txt`](../../../data/services/pluto-tv.txt) |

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
| [pluto-tv.yaml](./pluto-tv.yaml) | classical | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pluto-tv/pluto-tv.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pluto-tv/pluto-tv.yaml) |
| [pluto-tv_domain.txt](./pluto-tv_domain.txt) | domain | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pluto-tv/pluto-tv_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pluto-tv/pluto-tv_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  pluto-tv:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pluto-tv/pluto-tv.yaml
    path: ./rules/pluto-tv.yaml
    interval: 86400

rules:
  - RULE-SET,pluto-tv,Pluto TV
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  pluto-tv-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pluto-tv/pluto-tv_domain.txt
    path: ./rules/pluto-tv_domain.txt
    interval: 86400

rules:
  - RULE-SET,pluto-tv-domain,Pluto TV
```

- 示例里的 `Pluto TV` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向 Pluto TV 提供服务的地区的节点**：Pluto TV 免费观看，在美国、拉美和欧洲部分国家提供，按 IP 判断地区，频道和片库各不相同。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/plutotv)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（`Pluto TV`）
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`pluto_tv`）
- 社区工具：[yt-dlp 的 Pluto TV 提取器](https://github.com/yt-dlp/yt-dlp/blob/master/yt_dlp/extractor/plutotv.py)、[streamlink 的 Pluto 插件](https://github.com/streamlink/streamlink/blob/master/src/streamlink/plugins/pluto.py)
- 官方网页版：[pluto.tv/](https://pluto.tv/)
