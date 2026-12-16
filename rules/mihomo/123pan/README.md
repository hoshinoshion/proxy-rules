<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 123 云盘

123 云盘：网页版、客户端与开放平台接口、登录、上传下载，以及分享链接用的各个短域名

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://www.123pan.com |
| 探索时间 | 2026-12-16 |
| 源文件 | [`data/services/123pan.txt`](../../../data/services/123pan.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 17 |
| **合计** | **17** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [123pan.yaml](./123pan.yaml) | classical | 17 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/123pan/123pan.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/123pan/123pan.yaml) |
| [123pan_domain.txt](./123pan_domain.txt) | domain | 17 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/123pan/123pan_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/123pan/123pan_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  123pan:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/123pan/123pan.yaml
    path: ./rules/123pan.yaml
    interval: 86400

rules:
  - RULE-SET,123pan,123 云盘
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  123pan-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/123pan/123pan_domain.txt
    path: ./rules/123pan_domain.txt
    interval: 86400

rules:
  - RULE-SET,123pan-domain,123 云盘
```

- 示例里的 `123 云盘` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。

## 注意事项

- 123 云盘是中国大陆服务，**一般设为直连**；在海外使用时可指向中国大陆节点。

## 数据来源

- 社区工具：[OpenList 123 云盘驱动](https://github.com/OpenListTeam/OpenList/tree/main/drivers/123)（登录 `login.123pan.com`、开放平台 `open-api.123pan.com`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-netdisk-cn)（`category-netdisk-cn` 的 123 云盘部分，含分享用的 `1232xx.com` 等域名）
- 官方网页版：[www.123pan.com/](https://www.123pan.com/)、[www.123pan.com/download](https://www.123pan.com/download)
