<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Box

Box：网页版、Box Drive 与手机客户端、上传下载与分享链接、Box Notes、Box Sign、各地区数据区（Box Zones）与开发者接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.box.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/box.txt`](../../../data/services/box.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 6 |
| **合计** | **10** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [box.yaml](./box.yaml) | classical | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/box/box.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/box/box.yaml) |
| [box_domain.txt](./box_domain.txt) | domain | 10 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/box/box_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/box/box_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  box:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/box/box.yaml
    path: ./rules/box.yaml
    interval: 86400

rules:
  - RULE-SET,box,Box
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  box-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/box/box_domain.txt
    path: ./rules/box_domain.txt
    interval: 86400

rules:
  - RULE-SET,box-domain,Box
```

- 示例里的 `Box` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- Box 在中国大陆访问不稳定，**一般走代理**。
- 收录官方防火墙说明里的 Box 专用第三方主机（Zendesk 帮助中心、Adobe 统计、Sentry 错误上报）；Office 在线预览、字体、jsDelivr 等多家共用的主机不收。Box 的 AS33011 没有对外宣告网段，不加 IP 规则。

## 数据来源

- 官方文档：[Box 防火墙设置](https://support.box.com/hc/en-us/articles/33552262497683-Configuring-A-Firewall-For-Box-Applications-and-Services)、[Box Zones 新域名](https://support.box.com/hc/en-us/articles/16726358708371-New-Box-Zones-Domains)
- 社区工具：[rclone Box 后端](https://github.com/rclone/rclone/tree/master/backend/box)（`api.box.com`、`upload.box.com`、`app.box.com`）
- 第三方分析：[Netify Box](https://www.netify.ai/resources/applications/box-net)（人工核对）
- 官方网页版：[www.box.com/](https://www.box.com/)、[app.box.com/login](https://app.box.com/login)
