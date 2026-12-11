<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Apple Podcasts

Apple 播客 App 与 podcasts.apple.com 网页版的目录、搜索与订阅接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 音乐 |
| 官网 | https://podcasts.apple.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 源文件 | [`data/services/apple-podcasts.txt`](../../../data/services/apple-podcasts.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [apple-podcasts.yaml](./apple-podcasts.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-podcasts/apple-podcasts.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-podcasts/apple-podcasts.yaml) |
| [apple-podcasts_domain.txt](./apple-podcasts_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-podcasts/apple-podcasts_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-podcasts/apple-podcasts_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  apple-podcasts:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-podcasts/apple-podcasts.yaml
    path: ./rules/apple-podcasts.yaml
    interval: 86400

rules:
  - RULE-SET,apple-podcasts,Apple Podcasts
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  apple-podcasts-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-podcasts/apple-podcasts_domain.txt
    path: ./rules/apple-podcasts_domain.txt
    interval: 86400

rules:
  - RULE-SET,apple-podcasts-domain,Apple Podcasts
```

- 示例里的 `Apple Podcasts` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Apple 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Apple 之前，否则会被它先匹配。

## 注意事项

- **看情况选择直连或代理**：Apple 播客的目录按 Apple 账号地区显示，直连一般就能用；外区账号加载慢时再把本规则指向代理。本规则已被 [Apple](../apple/) 合集包含，想走代理时写在 Apple 合集**之前**。
- 播客的音频文件由各节目自己的托管平台提供（不在 Apple 的域名下），所以本规则只影响目录、搜索和订阅，不影响下载速度。Apple 自己托管的付费订阅节目音频走 `itunes.apple.com` 下的主机，见 [Apple Music](../apple-music/) 规则。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/apple-podcasts)
- 官方网页版：[podcasts.apple.com](https://podcasts.apple.com/)（每周审计读取网页及其脚本里引用的域名）
