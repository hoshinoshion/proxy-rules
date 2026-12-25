<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 邮件收发

海外邮箱的客户端收发服务器（SMTP / IMAP / POP）：Gmail、Outlook / Microsoft 365、iCloud 邮件、Yahoo（含日本）、AOL、Yandex、Zoho、GMX、WEB.DE、mail.com、Mail.ru，以及只做邮件的 Proton Mail、Tuta、Fastmail 全站

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://support.google.com/mail/answer/7126229 |
| 探索时间 | 2026-12-14 |
| 源文件 | [`data/services/mail.txt`](../../../data/services/mail.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 43 |
| DOMAIN-SUFFIX | 6 |
| **合计** | **49** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [mail.yaml](./mail.yaml) | classical | 49 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mail/mail.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/mail/mail.yaml) |
| [mail_domain.txt](./mail_domain.txt) | domain | 49 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mail/mail_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/mail/mail_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  mail:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mail/mail.yaml
    path: ./rules/mail.yaml
    interval: 86400

rules:
  - RULE-SET,mail,Mail
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  mail-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mail/mail_domain.txt
    path: ./rules/mail_domain.txt
    interval: 86400

rules:
  - RULE-SET,mail-domain,Mail
```

- 示例里的 `Mail` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 要写在 [Google](../google/)、[Microsoft 365](../microsoft-365/)、[iCloud](../icloud/) 之前，`smtp.gmail.com` 等主机在这些规则的域名下。`outlook.office365.com` 也是 Outlook 网页版的入口。
- 网页版邮箱跟随各自服务的规则；Proton、Tuta、Fastmail 整站收录。不收国内邮箱。

## 数据来源

- 各邮箱官方的客户端设置说明：[Gmail](https://support.google.com/mail/answer/7126229)、[Outlook.com](https://support.microsoft.com/office/pop-imap-and-smtp-settings-for-outlook-com-d088b986-291d-42b8-9564-9c414e2aa040)、[iCloud 邮件](https://support.apple.com/102525)、[Fastmail](https://www.fastmail.help/hc/en-us/articles/1500000278342)
- [Thunderbird ISPDB](https://github.com/thunderbird/autoconfig/tree/master/ispdb)（Thunderbird 自动配置邮箱用的服务器数据库，各邮箱的 SMTP / IMAP / POP 主机名）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Mail)（`Mail`）
