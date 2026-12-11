<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# vivo

vivo 与 iQOO：官网与商城、vivo 账号、云服务、应用商店、系统更新、推送、蓝心大模型 / BlueOS，以及海外版服务（vivoglobal.com）

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://www.vivo.com.cn |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/vivo.txt`](../../../data/services/vivo.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 11 |
| **合计** | **11** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [vivo.yaml](./vivo.yaml) | classical | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/vivo/vivo.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/vivo/vivo.yaml) |
| [vivo_domain.txt](./vivo_domain.txt) | domain | 11 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/vivo/vivo_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/vivo/vivo_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  vivo:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/vivo/vivo.yaml
    path: ./rules/vivo.yaml
    interval: 86400

rules:
  - RULE-SET,vivo,vivo
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  vivo-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/vivo/vivo_domain.txt
    path: ./rules/vivo_domain.txt
    interval: 86400

rules:
  - RULE-SET,vivo-domain,vivo
```

- 示例里的 `vivo` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 本规则同时包含中国大陆（`vivo.com.cn`）和海外（`vivoglobal.com`）的服务。vivo 手机的系统服务（云服务、应用商店、推送、系统更新等）后台连接很多，中国大陆的手机**一般设为直连**；海外版手机可以按需要指向所在地区的节点。
- 部分下载和图片走阿里云、腾讯云、Akamai 等第三方 CDN 的共用主机，无法单独区分，没有收录。
- 不收 `bbk.com`、`gdbbk.com` 等步步高（BBK）集团域名：步步高教育电子等是独立公司，不是 vivo 的服务。

## 数据来源

- 公司域名：[Netify：vivo](https://www.netify.ai/resources/applications/vivo)（`vivo.com.cn`、`vivo.com`、`vivoglobal.com`，人工核对）；[vivo 开发者文档](https://swsdl.vivo.com.cn/appstore/developer/uploadfile/20191210/we5XL6/PUSH-UPS-API接口文档%20-%202.7.0版.pdf)（推送接口在 `vivo.com.cn` 下）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/vivo)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Vivo)（交叉核对，不收步步高集团域名）
- 官方网页版：[www.vivo.com.cn/](https://www.vivo.com.cn/)（每周审计读取网页及其脚本里引用的域名）
