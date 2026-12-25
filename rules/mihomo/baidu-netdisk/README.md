<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 百度网盘

百度网盘（百度云）：网页版、客户端与开放平台接口、上传下载、分享链接，以及登录用的百度账号主机

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://pan.baidu.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/baidu-netdisk.txt`](../../../data/services/baidu-netdisk.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 5 |
| DOMAIN-SUFFIX | 4 |
| **合计** | **9** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [baidu-netdisk.yaml](./baidu-netdisk.yaml) | classical | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/baidu-netdisk/baidu-netdisk.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/baidu-netdisk/baidu-netdisk.yaml) |
| [baidu-netdisk_domain.txt](./baidu-netdisk_domain.txt) | domain | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/baidu-netdisk/baidu-netdisk_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/baidu-netdisk/baidu-netdisk_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  baidu-netdisk:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/baidu-netdisk/baidu-netdisk.yaml
    path: ./rules/baidu-netdisk.yaml
    interval: 86400

rules:
  - RULE-SET,baidu-netdisk,Baidu Netdisk
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  baidu-netdisk-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/baidu-netdisk/baidu-netdisk_domain.txt
    path: ./rules/baidu-netdisk_domain.txt
    interval: 86400

rules:
  - RULE-SET,baidu-netdisk-domain,Baidu Netdisk
```

- 示例里的 `Baidu Netdisk` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 百度网盘是中国大陆服务，**一般设为直连**；在海外使用时可指向中国大陆节点。
- 只收网盘自己的主机和登录主机，不收整个 `baidu.com`。海外版 TeraBox 见「TeraBox」规则，两者没有重叠。

## 数据来源

- 社区工具：[OpenList 百度网盘驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/baidu_netdisk)（`pan.baidu.com`、`d.pcs.baidu.com`、`openapi.baidu.com`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-netdisk-cn)（`category-netdisk-cn` 的 `pan.baidu.com`，`baidu` 的 `baidupcs.com`）
- 官方网页版：[pan.baidu.com/](https://pan.baidu.com/)、[pan.baidu.com/download](https://pan.baidu.com/download)
