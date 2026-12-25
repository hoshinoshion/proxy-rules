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
| [baidu-netdisk.list](./baidu-netdisk.list) | RULE-SET | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/baidu-netdisk/baidu-netdisk.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/baidu-netdisk/baidu-netdisk.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/baidu-netdisk/baidu-netdisk.list,Baidu Netdisk
```

- 示例里的 `Baidu Netdisk` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 百度网盘是中国大陆服务，**一般设为直连**；在海外使用时可指向中国大陆节点。
- 只收网盘自己的主机和登录主机，不收整个 `baidu.com`。海外版 TeraBox 见「TeraBox」规则，两者没有重叠。

## 数据来源

- 社区工具：[OpenList 百度网盘驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/baidu_netdisk)（`pan.baidu.com`、`d.pcs.baidu.com`、`openapi.baidu.com`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-netdisk-cn)（`category-netdisk-cn` 的 `pan.baidu.com`，`baidu` 的 `baidupcs.com`）
- 官方网页版：[pan.baidu.com/](https://pan.baidu.com/)、[pan.baidu.com/download](https://pan.baidu.com/download)
