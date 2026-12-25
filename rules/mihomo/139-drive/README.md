<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 中国移动云盘

中国移动云盘（原和彩云）：网页版、客户端接口、上传下载与分享链接

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://yun.139.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/139-drive.txt`](../../../data/services/139-drive.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [139-drive.yaml](./139-drive.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/139-drive/139-drive.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/139-drive/139-drive.yaml) |
| [139-drive_domain.txt](./139-drive_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/139-drive/139-drive_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/139-drive/139-drive_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  139-drive:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/139-drive/139-drive.yaml
    path: ./rules/139-drive.yaml
    interval: 86400

rules:
  - RULE-SET,139-drive,China Mobile Cloud
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  139-drive-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/139-drive/139-drive_domain.txt
    path: ./rules/139-drive_domain.txt
    interval: 86400

rules:
  - RULE-SET,139-drive-domain,China Mobile Cloud
```

- 示例里的 `China Mobile Cloud` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 中国移动云盘是中国大陆服务，**一般设为直连**；在海外使用时可指向中国大陆节点。
- 只收云盘主机，不收整个 `139.com`（139 邮箱）和 `10086.cn`（中国移动网上营业厅）。

## 数据来源

- 社区工具：[OpenList 中国移动云盘驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/139)（`yun.139.com` 下的个人、家庭、群组接口，以及 `aas.caiyun.feixin.10086.cn`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-netdisk-cn)（`category-netdisk-cn` 的 `yun.139.com`）
- 官方网页版：[yun.139.com/](https://yun.139.com/)、[yun.139.com/w/](https://yun.139.com/w/)
