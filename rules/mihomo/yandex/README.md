<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Yandex

Yandex 全部服务：搜索、Yandex 账号、邮件、云盘（Yandex Disk）、地图、浏览器、翻译、音乐、Kinopoisk、Market、Go / Yango、Yandex Cloud 控制台、Alice 与 Shedevrum 等

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://yandex.com |
| 探索时间 | 2026-12-16 |
| ASN | AS13238 |
| 源文件 | [`data/services/yandex.txt`](../../../data/services/yandex.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 5 |
| DOMAIN-SUFFIX | 112 |
| IP-CIDR | 14 |
| IP-CIDR6 | 1 |
| **合计** | **132** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [yandex.yaml](./yandex.yaml) | classical | 132 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yandex/yandex.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/yandex/yandex.yaml) |
| [yandex_domain.txt](./yandex_domain.txt) | domain | 117 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yandex/yandex_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/yandex/yandex_domain.txt) |
| [yandex_ipcidr.txt](./yandex_ipcidr.txt) | ipcidr | 15 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yandex/yandex_ipcidr.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/yandex/yandex_ipcidr.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  yandex:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yandex/yandex.yaml
    path: ./rules/yandex.yaml
    interval: 86400

rules:
  - RULE-SET,yandex,Yandex
```

追求匹配性能时，可改用分开的 domain + ipcidr 规则集：

```yaml
rule-providers:
  yandex-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yandex/yandex_domain.txt
    path: ./rules/yandex_domain.txt
    interval: 86400
  yandex-ipcidr:
    type: http
    behavior: ipcidr
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yandex/yandex_ipcidr.txt
    path: ./rules/yandex_ipcidr.txt
    interval: 86400

rules:
  - RULE-SET,yandex-domain,Yandex
  - RULE-SET,yandex-ipcidr,Yandex,no-resolve
```

- 示例里的 `Yandex` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- Yandex 是俄罗斯服务，在中国大陆可以直连但速度不稳定，按需要选择节点；部分服务（如 Kinopoisk、音乐）限俄罗斯等地区 IP。
- 不收 `yandexcloud.net`（Yandex Cloud 上客户自己的存储桶和应用，只收 Yandex 自己网页用的 `ui-cdn.yandexcloud.net`）和广告平台 `yandexadexchange.net`（在「广告」规则里）。IP 规则只用 Yandex 自己的 AS13238，不用 Yandex Cloud 的 AS200350（客户的服务器）。
- 「IP 查询」「测速」「邮件收发」「广告」规则收了 Yandex 的 `internet.yandex.*`、`ipv4-internet.yandex.net`、`smtp.yandex.com`、`an.yandex.ru` 等主机，这些规则要写在本规则之前。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/yandex)（`yandex`，含 `kinopoisk`，去掉 `@ads`）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Yandex)（`Yandex`）
- 社区工具：[rclone Yandex Disk 后端](https://github.com/rclone/rclone/tree/master/backend/yandex)、[OpenList Yandex Disk 驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/yandex_disk)（`cloud-api.yandex.net`、`oauth.yandex.com`）
- ASN：[ipverse/as-ip-blocks](https://github.com/ipverse/as-ip-blocks)（AS13238）
- 官方网页版：[360.yandex.com/disk/](https://360.yandex.com/disk/)、[yandex.com/](https://yandex.com/)、[disk.yandex.com/](https://disk.yandex.com/)
