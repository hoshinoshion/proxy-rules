<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Crunchyroll

索尼旗下的动画流媒体 Crunchyroll：网页、App 接口、播放服务与视频授权

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.crunchyroll.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/crunchyroll.txt`](../../../data/services/crunchyroll.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 3 |
| PROCESS-NAME | 1 |
| **合计** | **7** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [crunchyroll.yaml](./crunchyroll.yaml) | classical | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/crunchyroll/crunchyroll.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/crunchyroll/crunchyroll.yaml) |
| [crunchyroll_domain.txt](./crunchyroll_domain.txt) | domain | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/crunchyroll/crunchyroll_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/crunchyroll/crunchyroll_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  crunchyroll:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/crunchyroll/crunchyroll.yaml
    path: ./rules/crunchyroll.yaml
    interval: 86400

rules:
  - RULE-SET,crunchyroll,Crunchyroll
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  crunchyroll-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/crunchyroll/crunchyroll_domain.txt
    path: ./rules/crunchyroll_domain.txt
    interval: 86400

rules:
  - RULE-SET,crunchyroll-domain,Crunchyroll
```

- 示例里的 `Crunchyroll` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向你的 Crunchyroll 账号所在地区的节点**：Crunchyroll 在中国大陆以外的大多数国家提供服务，但按 IP 判断地区，各地片库和字幕语言不同（如部分番剧只在北美或欧洲上架）。
- 播放服务（`cr-play-service.prd.crunchyrollsvc.com`）和 DRM 授权（`cr-license-proxy.prd.crunchyrollsvc.com`）在 `crunchyrollsvc.com` 下。

## 数据来源

- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`crunchyroll`）
- 社区工具：[anidl/multi-downloader-nx](https://github.com/anidl/multi-downloader-nx/blob/master/modules/module.api-urls.ts)（Crunchyroll 下载器的接口地址）
- 官方网页版：[www.crunchyroll.com/](https://www.crunchyroll.com/)
