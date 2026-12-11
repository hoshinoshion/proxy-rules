<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Muse

Meta 的个人 AI 智能体 Muse（Meta 超级智能实验室出品，Muse Spark 模型驱动）：muse.ai 网页、Muse 应用、智能体云端沙盒与 Muse 硬件接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://ai.meta.com/muse/ |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Meta AI](../meta-ai/)、[Meta](../meta/) |
| 源文件 | [`data/services/muse.txt`](../../../data/services/muse.txt) |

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
| [muse.yaml](./muse.yaml) | classical | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/muse/muse.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/muse/muse.yaml) |
| [muse_domain.txt](./muse_domain.txt) | domain | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/muse/muse_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/muse/muse_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  muse:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/muse/muse.yaml
    path: ./rules/muse.yaml
    interval: 86400

rules:
  - RULE-SET,muse,Muse
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  muse-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/muse/muse_domain.txt
    path: ./rules/muse_domain.txt
    interval: 86400

rules:
  - RULE-SET,muse-domain,Muse
```

- 示例里的 `Muse` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Meta AI 或 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta AI 或 Meta 之前即可。

## 注意事项

- Muse 属于 Meta AI 体系，已被 Meta AI 规则和 Meta 合集包含，使用它们时不需要再单独添加本规则。
- Muse 用 Meta 账号登录，图片等资源走 `fbcdn.net`、`fbsbx.com`，网页还会用到 `meta.ai`；只用本规则时登录或图片可能走直连，建议同时添加 Meta AI、Facebook 规则，或直接使用 Meta 合集。在 WhatsApp 里和 Muse 聊天走的是 WhatsApp 的域名。
- Muse Code 与 Meta Model API 的网站和接口在 `dev.meta.ai`，由 Meta AI 规则的 `meta.ai` 覆盖。

## 数据来源

- 官方：Meta 开源的 [muse-gadget-sdk](https://github.com/facebookincubator/muse-gadget-sdk/blob/main/linux/src/musegadget/server_hosts.py)（Muse 接口 `api.muse.ai`、`hatch-api.meta.ai` 与智能体接入点 `hatch.metaaivm.com`）
- 官方：[Muse 产品页](https://ai.meta.com/muse/)、[发布公告](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)（网页版为 muse.ai）
- [AdGuard 屏蔽服务列表 meta_ai](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)
- [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/meta-ai.list)、[v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/meta-ai)
- Android 包名 com.facebook.aura：[Uptodown「Muse from Meta」](https://com-facebook-aura.en.uptodown.com/android)、[Android Infotech](https://www.androidinfotech.com/sideload-the-meta-muse-app-on-android-phones/)
