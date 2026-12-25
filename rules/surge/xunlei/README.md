<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 迅雷

迅雷全部服务：迅雷下载（P2P 加速、索引服务器）、迅雷云盘、迅雷账号与会员、迅雷浏览器、迅雷国际版、光鸭云盘、网心科技（网心云、玩客云），以及迅雷旗下其他网站

| 项目 | 内容 |
| --- | --- |
| 分类 | 下载 |
| 官网 | https://www.xunlei.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/xunlei.txt`](../../../data/services/xunlei.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 40 |
| PROCESS-NAME | 1 |
| **合计** | **41** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [xunlei.list](./xunlei.list) | RULE-SET | 41 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/xunlei/xunlei.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/xunlei/xunlei.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/xunlei/xunlei.list,Xunlei
```

- 示例里的 `Xunlei` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 迅雷是中国大陆服务，**一般设为直连**。迅雷的 P2P 下载流量很大，不建议走代理。
- 「PikPak」规则不收迅雷的 `sandai.net`，两个规则没有重叠的域名。

## 数据来源

- 社区工具：[OpenList 迅雷云盘驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/thunder)（`api-pan.xunlei.com`、账号 `xluser-ssl.xunlei.com`）、[迅雷浏览器驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/thunder_browser)、[迅雷国际版驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/thunderx)（`xunleix.com`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/xunlei)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Xunlei)（`Xunlei`）
- 官方网页版：[www.xunlei.com/](https://www.xunlei.com/)、[pan.xunlei.com/](https://pan.xunlei.com/)、[dl.xunlei.com/](https://dl.xunlei.com/)
