<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# MEGA

MEGA：网页版、桌面与手机客户端、上传下载与分享链接、MEGA S4 对象存储、Transfer.it 文件传送与 MEGA VPN / Pass

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://mega.io |
| 探索时间 | 2026-12-16 |
| ASN | AS205809、AS152880 |
| 源文件 | [`data/services/mega.txt`](../../../data/services/mega.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 7 |
| IP-CIDR | 9 |
| IP-CIDR6 | 13 |
| PROCESS-NAME | 1 |
| **合计** | **30** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [mega.yaml](./mega.yaml) | classical | 30 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mega/mega.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/mega/mega.yaml) |
| [mega_domain.txt](./mega_domain.txt) | domain | 7 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mega/mega_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/mega/mega_domain.txt) |
| [mega_ipcidr.txt](./mega_ipcidr.txt) | ipcidr | 22 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mega/mega_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/mega/mega_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  mega:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mega/mega.yaml
    path: ./rules/mega.yaml
    interval: 86400

rules:
  - RULE-SET,mega,MEGA
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  mega-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mega/mega_domain.txt
    path: ./rules/mega_domain.txt
    interval: 86400
  mega-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/mega/mega_ipcidr.txt
    path: ./rules/mega_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,mega-domain,MEGA
  - RULE-SET,mega-ipcidr,MEGA,no-resolve
```

- 示例里的 `MEGA` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- MEGA 在中国大陆无法直连，**需要走代理**。
- IP 规则用 MEGA 自己的 AS205809（MEGA Privacy Kft.）和 AS152880（Mega Limited），文件存储节点 `*.userstorage.mega.co.nz` 就在这些网段里，客户端也会直接用 IP 连接。

## 数据来源

- 社区工具：[rclone MEGA 后端](https://github.com/rclone/rclone/tree/master/backend/mega)、[OpenList MEGA 驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/mega)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/mega)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/MEGA)（`MEGA`，含 IP 段与 Android 包名）
- ASN：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS205809、AS152880）
- 官方网页版：[mega.io/](https://mega.io/)、[mega.nz/](https://mega.nz/)、[mega.io/desktop](https://mega.io/desktop)
