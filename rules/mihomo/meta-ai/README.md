<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Meta AI

Meta AI 助手、Muse 个人 AI 智能体（muse.ai、智能体云端沙盒、Muse 硬件接口）、Vibes AI 视频、Meta AI 应用与 AI 眼镜、Llama 官网与模型下载、Muse Code / Meta Model API、AI 生成内容 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.meta.ai |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/meta-ai.txt`](../../../data/services/meta-ai.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 7 |
| PROCESS-NAME | 2 |
| **合计** | **13** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [meta-ai.yaml](./meta-ai.yaml) | classical | 13 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/meta-ai/meta-ai.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/meta-ai/meta-ai.yaml) |
| [meta-ai_domain.txt](./meta-ai_domain.txt) | domain | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/meta-ai/meta-ai_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/meta-ai/meta-ai_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  meta-ai:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/meta-ai/meta-ai.yaml
    path: ./rules/meta-ai.yaml
    interval: 86400

rules:
  - RULE-SET,meta-ai,Meta AI
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  meta-ai-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/meta-ai/meta-ai_domain.txt
    path: ./rules/meta-ai_domain.txt
    interval: 86400

rules:
  - RULE-SET,meta-ai-domain,Meta AI
```

- 示例里的 `Meta AI` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta 之前即可。

## 注意事项

- 2026-12 起 Muse 不再单独成规则，并入本规则：Muse 用 Meta 账号登录，网页和接口与 Meta AI 共用 `meta.ai`、`metaaivm.com`，单独分流反而容易漏。
- Muse 的图片等资源走 `fbcdn.net`、`fbsbx.com`（Facebook 规则）；只用本规则时这些请求可能走直连，建议同时添加 Facebook 规则，或直接使用 Meta 合集。
- Meta AI 应用（Android 包名 com.facebook.stella，原 Meta View）也是 Ray-Ban Meta 等 AI 眼镜的配套应用。
- 在 Facebook、Instagram、WhatsApp 应用内使用 Meta AI 时，请求走的是这些应用自己的域名，由对应规则匹配。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/meta-ai)（人工筛选）
- [AdGuard 屏蔽服务列表 meta_ai](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)
- [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/meta-ai.list)（专门维护的 AI 服务分流列表）
- 官方：Llama 模型下载地址 `llamameta.net` 见 [meta-llama/llama-models](https://github.com/meta-llama/llama-models/blob/main/models/sku_list.py)；Muse Code / Meta Model API 在 [dev.meta.ai](https://dev.meta.ai/products/muse-code)
- 官方：Meta 开源的 [muse-gadget-sdk](https://github.com/facebookincubator/muse-gadget-sdk/blob/main/linux/src/musegadget/server_hosts.py)（Muse 接口 `api.muse.ai`、`hatch-api.meta.ai` 与智能体接入点 `hatch.metaaivm.com`）；[Muse 产品页](https://ai.meta.com/muse/)、[发布公告](https://about.fb.com/news/2026/09/introducing-muse-personal-ai-agent/)
- Muse 的 Android 包名 com.facebook.aura：[Uptodown「Muse from Meta」](https://com-facebook-aura.en.uptodown.com/android)、[Android Infotech](https://www.androidinfotech.com/sideload-the-meta-muse-app-on-android-phones/)
- Vibes 独立网页版 vibes.ai：[TestingCatalog](https://www.testingcatalog.com/early-look-meta-silently-launches-vibes-ai-editor-to-challenge-rivals/)、[aifeed.dev](https://aifeed.dev/p/meta-quietly-launches-vibes-an-ai-video-editor)
