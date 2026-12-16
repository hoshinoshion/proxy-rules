<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Dropbox

Dropbox：网页版、桌面与手机客户端、上传下载与分享链接、Dropbox Paper、Dash、DocSend、Dropbox Sign（原 HelloSign）与 HelloFax

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.dropbox.com |
| 探索时间 | 2026-12-16 |
| ASN | AS19679 |
| 源文件 | [`data/services/dropbox.txt`](../../../data/services/dropbox.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 23 |
| IP-CIDR | 4 |
| IP-CIDR6 | 1 |
| **合计** | **32** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [dropbox.yaml](./dropbox.yaml) | classical | 32 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dropbox/dropbox.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/dropbox/dropbox.yaml) |
| [dropbox_domain.txt](./dropbox_domain.txt) | domain | 27 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dropbox/dropbox_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/dropbox/dropbox_domain.txt) |
| [dropbox_ipcidr.txt](./dropbox_ipcidr.txt) | ipcidr | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dropbox/dropbox_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/dropbox/dropbox_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  dropbox:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dropbox/dropbox.yaml
    path: ./rules/dropbox.yaml
    interval: 86400

rules:
  - RULE-SET,dropbox,Dropbox
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  dropbox-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dropbox/dropbox_domain.txt
    path: ./rules/dropbox_domain.txt
    interval: 86400
  dropbox-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/dropbox/dropbox_ipcidr.txt
    path: ./rules/dropbox_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,dropbox-domain,Dropbox
  - RULE-SET,dropbox-ipcidr,Dropbox,no-resolve
```

- 示例里的 `Dropbox` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- Dropbox 在中国大陆无法直连，**需要走代理**。
- IP 规则用 Dropbox 自己的 AS19679（Dropbox 官方防火墙说明里指向的 IP 分配）。
- 收录官方列出的 Dropbox 专用第三方主机：Paper 附件的 S3 存储桶、Zendesk 帮助中心、Arkose 人机验证、帮助中心搜索（Coveo）。

## 数据来源

- 官方文档：[Dropbox 官方域名列表](https://help.dropbox.com/security/official-domains)（含存放用户数据的主机）、[桌面客户端防火墙设置](https://help.dropbox.com/installs/configuring-firewall)
- 社区工具：[rclone Dropbox 后端](https://github.com/rclone/rclone/tree/master/backend/dropbox)、[OpenList Dropbox 驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/dropbox)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/dropbox)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Dropbox)（`Dropbox`）
- 官方网页版：[www.dropbox.com/](https://www.dropbox.com/)、[www.dropbox.com/install](https://www.dropbox.com/install)、[www.dropbox.com/features](https://www.dropbox.com/features)
