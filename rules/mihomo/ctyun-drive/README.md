<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 天翼云盘

天翼云盘（中国电信）：网页版、客户端接口、上传下载、分享链接，以及登录用的天翼账号主机

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://cloud.189.cn |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/ctyun-drive.txt`](../../../data/services/ctyun-drive.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [ctyun-drive.yaml](./ctyun-drive.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ctyun-drive/ctyun-drive.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ctyun-drive/ctyun-drive.yaml) |
| [ctyun-drive_domain.txt](./ctyun-drive_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ctyun-drive/ctyun-drive_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/ctyun-drive/ctyun-drive_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  ctyun-drive:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ctyun-drive/ctyun-drive.yaml
    path: ./rules/ctyun-drive.yaml
    interval: 86400

rules:
  - RULE-SET,ctyun-drive,Ctyun Drive
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  ctyun-drive-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/ctyun-drive/ctyun-drive_domain.txt
    path: ./rules/ctyun-drive_domain.txt
    interval: 86400

rules:
  - RULE-SET,ctyun-drive-domain,Ctyun Drive
```

- 示例里的 `Ctyun Drive` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 天翼云盘是中国大陆服务，**一般设为直连**；在海外使用时可指向中国大陆节点。
- 只收天翼云盘和天翼账号登录的主机，不收整个 `189.cn`（中国电信网上营业厅等）和天翼云（`ctyun.cn`，企业云计算）。

## 数据来源

- 社区工具：[OpenList 天翼云盘驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/189pc)（`cloud.189.cn`、`api.cloud.189.cn`、`upload.cloud.189.cn`、登录 `open.e.189.cn`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-netdisk-cn)（`category-netdisk-cn` 的 `cloud.189.cn`）
- 官方网页版：[cloud.189.cn/](https://cloud.189.cn/)、[cloud.189.cn/web/main/](https://cloud.189.cn/web/main/)、[cloud.189.cn/web/download/](https://cloud.189.cn/web/download/)
