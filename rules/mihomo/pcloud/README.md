<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# pCloud

pCloud：网页版、pCloud Drive 与手机客户端、美国与欧洲数据区接口、上传下载与分享链接

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.pcloud.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/pcloud.txt`](../../../data/services/pcloud.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [pcloud.yaml](./pcloud.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pcloud/pcloud.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pcloud/pcloud.yaml) |
| [pcloud_domain.txt](./pcloud_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pcloud/pcloud_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pcloud/pcloud_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  pcloud:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pcloud/pcloud.yaml
    path: ./rules/pcloud.yaml
    interval: 86400

rules:
  - RULE-SET,pcloud,pCloud
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  pcloud-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pcloud/pcloud_domain.txt
    path: ./rules/pcloud_domain.txt
    interval: 86400

rules:
  - RULE-SET,pcloud-domain,pCloud
```

- 示例里的 `pCloud` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- pCloud 从中国大陆访问时**一般走代理**。
- 美国数据区接口是 `api.pcloud.com`，欧洲数据区是 `eapi.pcloud.com`，下载主机也都在 `pcloud.com` 下。

## 数据来源

- 社区工具：[rclone pCloud 后端](https://github.com/rclone/rclone/tree/master/backend/pcloud)（`api.pcloud.com`、`eapi.pcloud.com`、`my.pcloud.com`）
- 官方网页版：[www.pcloud.com/](https://www.pcloud.com/)、[www.pcloud.com/download-free-online-cloud-file-storage.html](https://www.pcloud.com/download-free-online-cloud-file-storage.html)、[my.pcloud.com/](https://my.pcloud.com/)
