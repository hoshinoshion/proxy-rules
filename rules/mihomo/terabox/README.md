<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# TeraBox

TeraBox（百度网盘海外版，原 Dubox）：网页版、客户端接口、上传下载，以及分享链接用的各个镜像域名

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.terabox.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/terabox.txt`](../../../data/services/terabox.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 17 |
| **合计** | **17** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [terabox.yaml](./terabox.yaml) | classical | 17 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/terabox/terabox.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/terabox/terabox.yaml) |
| [terabox_domain.txt](./terabox_domain.txt) | domain | 17 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/terabox/terabox_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/terabox/terabox_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  terabox:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/terabox/terabox.yaml
    path: ./rules/terabox.yaml
    interval: 86400

rules:
  - RULE-SET,terabox,TeraBox
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  terabox-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/terabox/terabox_domain.txt
    path: ./rules/terabox_domain.txt
    interval: 86400

rules:
  - RULE-SET,terabox-domain,TeraBox
```

- 示例里的 `TeraBox` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- TeraBox 面向海外用户，从中国大陆访问时**一般走代理**；与「百度网盘」规则没有重叠的域名。
- 分享链接经常换用镜像域名（`1024tera.com`、`terasharelink.com`、`4funbox.com` 等），新域名依靠每周审计补充。

## 数据来源

- 社区工具：[OpenList TeraBox 驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/terabox)
- 社区工具：[Trabx terabox.py](https://huggingface.co/spaces/understanding/Trabx/blob/main/terabox.py)（TeraBox 分享链接下载工具，列出 `mirrobox.com`、`momerybox.com`、`tibibox.com`、`terabox.app` 等分享镜像域名）
- 第三方分析：[Netify TeraBox](https://www.netify.ai/resources/applications/terabox)（`terabox.com`、`nephobox.com`、`dubox.com`；人工核对）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/terabox)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/TeraBox)（`TeraBox`）
- 官方网页版：[www.terabox.com/](https://www.terabox.com/)、[www.terabox.com/download](https://www.terabox.com/download)
