<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Proton

Proton 全部服务：Proton 账号、Mail、Calendar、Drive、Pass、VPN、Wallet、Lumo（AI 助手），以及旗下的 SimpleLogin 与 Standard Notes

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://proton.me |
| 探索时间 | 2026-12-16 |
| ASN | AS62371 |
| 源文件 | [`data/services/proton.txt`](../../../data/services/proton.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 12 |
| IP-CIDR | 8 |
| IP-CIDR6 | 5 |
| **合计** | **25** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [proton.yaml](./proton.yaml) | classical | 25 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/proton/proton.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/proton/proton.yaml) |
| [proton_domain.txt](./proton_domain.txt) | domain | 12 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/proton/proton_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/proton/proton_domain.txt) |
| [proton_ipcidr.txt](./proton_ipcidr.txt) | ipcidr | 13 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/proton/proton_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/proton/proton_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  proton:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/proton/proton.yaml
    path: ./rules/proton.yaml
    interval: 86400

rules:
  - RULE-SET,proton,Proton
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  proton-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/proton/proton_domain.txt
    path: ./rules/proton_domain.txt
    interval: 86400
  proton-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/proton/proton_ipcidr.txt
    path: ./rules/proton_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,proton-domain,Proton
  - RULE-SET,proton-ipcidr,Proton,no-resolve
```

- 示例里的 `Proton` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- Proton 在中国大陆无法直连，**需要走代理**。
- IP 规则用 Proton 官方说明里的 AS62371（Proton AG）。不收 Proton VPN 的 VPN 服务器网段：连 VPN 本身不该再经过代理。
- 「邮件收发」规则也整站收录了 `proton.me`、`protonmail.com`、`protonmail.ch`，两个规则一起使用时谁写在前面都可以。

## 数据来源

- 官方文档：[Proton Pass 防火墙设置](https://proton.me/support/pass-deploy-behind-firewall)（`account.proton.me`、`account-api.proton.me`、`pass-api.proton.me`，IP 以 AS62371 为准）
- 社区工具：[rclone Proton Drive 后端](https://github.com/rclone/rclone/tree/master/backend/protondrive)、[OpenList Proton Drive 驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/proton_drive)（`drive.proton.me`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/protonmail)（`protonmail`）
- ASN：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS62371）
- 官方网页版：[proton.me/](https://proton.me/)、[account.proton.me/](https://account.proton.me/)、[proton.me/drive/download](https://proton.me/drive/download)、[proton.me/mail/download](https://proton.me/mail/download)
