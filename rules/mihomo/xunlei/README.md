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
| [xunlei.yaml](./xunlei.yaml) | classical | 41 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xunlei/xunlei.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/xunlei/xunlei.yaml) |
| [xunlei_domain.txt](./xunlei_domain.txt) | domain | 40 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xunlei/xunlei_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/xunlei/xunlei_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  xunlei:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xunlei/xunlei.yaml
    path: ./rules/xunlei.yaml
    interval: 86400

rules:
  - RULE-SET,xunlei,Xunlei
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  xunlei-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xunlei/xunlei_domain.txt
    path: ./rules/xunlei_domain.txt
    interval: 86400

rules:
  - RULE-SET,xunlei-domain,Xunlei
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
