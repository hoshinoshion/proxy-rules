<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# iCloud

iCloud（含国区云上贵州运营的 iCloud）：同步、照片、云盘、备份、邮件、查找、CloudKit、iWork 协作与 iCloud 专用代理（Private Relay）

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.icloud.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 源文件 | [`data/services/icloud.txt`](../../../data/services/icloud.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 14 |
| **合计** | **16** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [icloud.yaml](./icloud.yaml) | classical | 16 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/icloud/icloud.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/icloud/icloud.yaml) |
| [icloud_domain.txt](./icloud_domain.txt) | domain | 16 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/icloud/icloud_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/icloud/icloud_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  icloud:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/icloud/icloud.yaml
    path: ./rules/icloud.yaml
    interval: 86400

rules:
  - RULE-SET,icloud,iCloud
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  icloud-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/icloud/icloud_domain.txt
    path: ./rules/icloud_domain.txt
    interval: 86400

rules:
  - RULE-SET,icloud-domain,iCloud
```

- 示例里的 `iCloud` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Apple 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Apple 之前，否则会被它先匹配。

## 注意事项

- **建议直连**：国区 Apple 账号的 iCloud 由云上贵州运营，数据在国内（`icloud.com.cn`），必须直连。外区账号的 iCloud 国内直连一般也能正常使用，速度通常比走代理快。
- **iCloud 专用代理（Private Relay）** 的入口 `mask.icloud.com`、`mask-h2.icloud.com` 也在本规则里（`icloud.com` 后缀）。它在中国大陆不提供，开着代理软件时也不建议同时打开，否则流量会绕过你的分流规则。
- 本规则已被 [Apple](../apple/) 合集包含。没有单独的 IP 规则：Apple 的 IP 段在 Apple 合集里。`me.com`、`mac.com` 是 iCloud 邮箱的旧域名，仍在使用。

## 数据来源

- 官方：Apple [在企业网络中使用 Apple 产品](https://support.apple.com/en-us/101555)（「iCloud」一节）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/icloud)（不收拼写变体与只做跳转的品牌保护域名）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/iCloud)（交叉核对）
- 官方网页版：[www.icloud.com](https://www.icloud.com/)（每周审计读取网页及其脚本里引用的域名）
