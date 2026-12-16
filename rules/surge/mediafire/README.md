<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# MediaFire

MediaFire：网页版、手机客户端、上传下载与分享链接

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.mediafire.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/mediafire.txt`](../../../data/services/mediafire.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 1 |
| **合计** | **1** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [mediafire.list](./mediafire.list) | RULE-SET | 1 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/mediafire/mediafire.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/mediafire/mediafire.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/mediafire/mediafire.list,MediaFire
```

- 示例里的 `MediaFire` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- MediaFire 从中国大陆访问时**一般走代理**。下载主机（`download*.mediafire.com`）也在 `mediafire.com` 下。

## 数据来源

- 社区工具：[OpenList MediaFire 驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/mediafire)（`www.mediafire.com`、`app.mediafire.com`）
