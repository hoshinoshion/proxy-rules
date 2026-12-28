<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 铁威马

铁威马（TerraMaster）：国际站与中国站官网、帮助中心、论坛、TerraMaster 账号、TOS 系统与应用更新下载、应用中心、TNAS.online 远程访问

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.terra-master.com |
| 探索时间 | 2026-12-28 |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/terramaster.txt`](../../../data/services/terramaster.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 5 |
| **合计** | **8** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [terramaster.yaml](./terramaster.yaml) | classical | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/terramaster/terramaster.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/terramaster/terramaster.yaml) |
| [terramaster_domain.txt](./terramaster_domain.txt) | domain | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/terramaster/terramaster_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/terramaster/terramaster_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  terramaster:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/terramaster/terramaster.yaml
    path: ./rules/terramaster.yaml
    interval: 86400

rules:
  - RULE-SET,terramaster,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  terramaster-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/terramaster/terramaster_domain.txt
    path: ./rules/terramaster_domain.txt
    interval: 86400

rules:
  - RULE-SET,terramaster-domain,DIRECT
```


## 注意事项

- **一般设为直连**：系统更新、应用下载、帮助中心和中国站都在阿里云上，国内有 CDN 节点；TNAS.online 的服务器在香港和内地。国际站论坛和技术支持页面使用 Cloudflare，打不开时再指向代理。
- 国际站和中国站共用账号、更新服务器和远程访问服务，所以不拆分国际、中国两条规则。
- TNAS.online 通过铁威马的服务器访问 NAS（`tnas.online/<TNAS ID>`、`<TNAS ID>.tnas.link`），不需要端口转发。铁威马没有自己的 DDNS 域名，TOS 的 DDNS 功能使用第三方服务商，这些域名不在本规则里。

## 数据来源

- 官方：[TNAS.online 远程访问故障排查指南](https://help.terra-master.com/faq/TNAS/network-servies/remote_access_guide)（列出远程访问使用的全部服务节点域名）、[TOS 帮助中心](https://help.terra-master.com/)（系统安装包、应用与工具的下载地址）、[TOS 应用开发文档](https://github.com/TerraMasterOfficial/app-pkg-tools)
- 国内节点：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/accelerated-domains.china.conf)（`terra-master.com`、`tnas.online`、`tnas.link`）
- 官方网页版：[www.terra-master.com](https://www.terra-master.com/)、[help.terra-master.com](https://help.terra-master.com/)、[tnas.online](https://tnas.online/)；中国站 [www.terramaster.cn](https://www.terramaster.cn/) 由脚本渲染，审计读取不了，人工核对
