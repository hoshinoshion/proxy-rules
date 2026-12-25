<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 阿里云盘

阿里云盘：网页版、客户端与开放平台接口、登录、上传下载与分享链接

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.alipan.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/aliyun-drive.txt`](../../../data/services/aliyun-drive.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 4 |
| **合计** | **4** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [aliyun-drive.yaml](./aliyun-drive.yaml) | classical | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/aliyun-drive/aliyun-drive.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/aliyun-drive/aliyun-drive.yaml) |
| [aliyun-drive_domain.txt](./aliyun-drive_domain.txt) | domain | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/aliyun-drive/aliyun-drive_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/aliyun-drive/aliyun-drive_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  aliyun-drive:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/aliyun-drive/aliyun-drive.yaml
    path: ./rules/aliyun-drive.yaml
    interval: 86400

rules:
  - RULE-SET,aliyun-drive,Aliyun Drive
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  aliyun-drive-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/aliyun-drive/aliyun-drive_domain.txt
    path: ./rules/aliyun-drive_domain.txt
    interval: 86400

rules:
  - RULE-SET,aliyun-drive-domain,Aliyun Drive
```

- 示例里的 `Aliyun Drive` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 阿里云盘是中国大陆服务，**一般设为直连**；在海外使用时可指向中国大陆节点。
- 2024 年起主域名由 `aliyundrive.com` 改为 `alipan.com`，旧域名仍在使用，一并收录。

## 数据来源

- 社区工具：[OpenList 阿里云盘驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/aliyundrive)（`api.alipan.com`、`auth.alipan.com`、开放平台 `openapi.alipan.com`、下载 `*-data.aliyundrive.net`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/aliyun-drive)
- 官方网页版：[www.alipan.com/](https://www.alipan.com/)、[www.alipan.com/drive/](https://www.alipan.com/drive/)
