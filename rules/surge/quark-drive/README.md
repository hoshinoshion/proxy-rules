<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 夸克网盘

夸克网盘：网页版、客户端与开放平台接口、上传下载与分享链接

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://pan.quark.cn |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/quark-drive.txt`](../../../data/services/quark-drive.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 2 |
| **合计** | **3** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [quark-drive.list](./quark-drive.list) | RULE-SET | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/quark-drive/quark-drive.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/quark-drive/quark-drive.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/quark-drive/quark-drive.list,Quark Drive
```

- 示例里的 `Quark Drive` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 夸克网盘是中国大陆服务，**一般设为直连**；在海外使用时可指向中国大陆节点。
- 只收网盘主机，不收整个 `quark.cn`（夸克浏览器、搜索、AI 等其他服务）。

## 数据来源

- 社区工具：[OpenList 夸克网盘驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/quark_uc)（网页版 `pan.quark.cn`、接口 `drive.quark.cn`、开放平台 `open-api-drive.quark.cn`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-netdisk-cn)（`category-netdisk-cn` 的 `pan.quark.cn`）
- 官方网页版：[pan.quark.cn/](https://pan.quark.cn/)、[pan.quark.cn/list](https://pan.quark.cn/list)
