<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Instagram

Instagram 网页、客户端、API 与图片视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.instagram.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/instagram.txt`](../../../data/services/instagram.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 12 |
| PROCESS-NAME | 3 |
| **合计** | **15** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [instagram.yaml](./instagram.yaml) | classical | 15 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/instagram/instagram.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/instagram/instagram.yaml) |
| [instagram_domain.txt](./instagram_domain.txt) | domain | 12 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/instagram/instagram_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/instagram/instagram_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  instagram:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/instagram/instagram.yaml
    path: ./rules/instagram.yaml
    interval: 86400

rules:
  - RULE-SET,instagram,Instagram
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  instagram-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/instagram/instagram_domain.txt
    path: ./rules/instagram_domain.txt
    interval: 86400

rules:
  - RULE-SET,instagram-domain,Instagram
```

- 示例里的 `Instagram` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta 之前即可。

## 注意事项

- Instagram 的部分图片和视频走 `fbcdn.net`（Facebook CDN），这部分包含在 Facebook 规则里；只用本规则时请同时添加 Facebook 规则，或直接使用 Meta 合集。
- 不含 IP 规则，原因同 Facebook。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/instagram)（人工筛选）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Instagram)
- Edits 包名 com.instagram.basel：[APKMirror「Edits, an Instagram app」](https://www.apkmirror.com/apk/instagram/edits-an-instagram-app/)
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（服务 `instagram`）
- 官方网页版：[www.instagram.com/](https://www.instagram.com/)（每周审计读取网页及其脚本里引用的域名）
