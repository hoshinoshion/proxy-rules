<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 蓝奏云

蓝奏云与蓝奏云优享版：网页版、上传下载，以及分享链接用的大量 lanzou*.com 等域名

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.lanzou.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/lanzou.txt`](../../../data/services/lanzou.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 34 |
| **合计** | **34** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [lanzou.yaml](./lanzou.yaml) | classical | 34 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lanzou/lanzou.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/lanzou/lanzou.yaml) |
| [lanzou_domain.txt](./lanzou_domain.txt) | domain | 34 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lanzou/lanzou_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/lanzou/lanzou_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  lanzou:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lanzou/lanzou.yaml
    path: ./rules/lanzou.yaml
    interval: 86400

rules:
  - RULE-SET,lanzou,Lanzou
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  lanzou-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/lanzou/lanzou_domain.txt
    path: ./rules/lanzou_domain.txt
    interval: 86400

rules:
  - RULE-SET,lanzou-domain,Lanzou
```

- 示例里的 `Lanzou` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 蓝奏云是中国大陆服务，**一般设为直连**；在海外使用时可指向中国大陆节点。
- 蓝奏云经常换分享域名，新域名依靠每周审计补充。

## 数据来源

- 社区工具：[OpenList 蓝奏云驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/lanzou)（网页版与上传 `pc.woozooo.com`、`up.woozooo.com`）、[OpenList 蓝奏云优享版驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/ilanzou)（`ilanzou.com`、`feijipan.com`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/lanzou)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/LanZouYun)（`LanZouYun`）
- 官方网页版：[www.lanzou.com/](https://www.lanzou.com/)、[pc.woozooo.com/](https://pc.woozooo.com/)、[www.ilanzou.com/](https://www.ilanzou.com/)
