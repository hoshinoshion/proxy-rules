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
| [proton.list](./proton.list) | RULE-SET | 25 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/proton/proton.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/proton/proton.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/proton/proton.list,Proton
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
