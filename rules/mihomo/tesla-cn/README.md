<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 特斯拉 中国

特斯拉中国大陆：tesla.cn 官网、中国区账号登录、Tesla App 中国区接口与 Fleet API 中国区

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.tesla.cn |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/tesla-cn.txt`](../../../data/services/tesla-cn.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 5 |
| **合计** | **5** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [tesla-cn.yaml](./tesla-cn.yaml) | classical | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tesla-cn/tesla-cn.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tesla-cn/tesla-cn.yaml) |
| [tesla-cn_domain.txt](./tesla-cn_domain.txt) | domain | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tesla-cn/tesla-cn_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/tesla-cn/tesla-cn_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  tesla-cn:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tesla-cn/tesla-cn.yaml
    path: ./rules/tesla-cn.yaml
    interval: 86400

rules:
  - RULE-SET,tesla-cn,特斯拉 中国
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  tesla-cn-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/tesla-cn/tesla-cn_domain.txt
    path: ./rules/tesla-cn_domain.txt
    interval: 86400

rules:
  - RULE-SET,tesla-cn-domain,特斯拉 中国
```

- 示例里的 `特斯拉 中国` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 中国大陆账号的 App、登录（`auth.tesla.cn`）和车辆接口（`*.vn.cloud.tesla.cn`）都在这里，**一般设为直连**。国际站见「特斯拉」规则，两个规则没有重叠的域名。
- 中国区 Tesla App 和国际版是同一个 App，按登录的账号区域连接不同的服务器，所以没有单独的进程规则。

## 数据来源

- 官方：[teslamotors/vehicle-command](https://github.com/teslamotors/vehicle-command)（SDK 信任 `tesla.cn`，中国区 Fleet API 为 `fleet-api.prd.cn.vn.cloud.tesla.cn`）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/tesla)（带 `@cn` 的部分）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Tesla)
- 官方网页版：[www.tesla.cn/](https://www.tesla.cn/)（每周审计读取网页及其脚本里引用的域名）
