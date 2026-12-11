<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 115 网盘

115 网盘（115 生活）：网页版、客户端接口、上传下载、云下载（离线下载）、视频转码播放与 115 开放平台

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://115.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/115.txt`](../../../data/services/115.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 14 |
| **合计** | **15** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [115.yaml](./115.yaml) | classical | 15 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/115/115.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/115/115.yaml) |
| [115_domain.txt](./115_domain.txt) | domain | 15 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/115/115_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/115/115_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  115:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/115/115.yaml
    path: ./rules/115.yaml
    interval: 86400

rules:
  - RULE-SET,115,115 网盘
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  115-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/115/115_domain.txt
    path: ./rules/115_domain.txt
    interval: 86400

rules:
  - RULE-SET,115-domain,115 网盘
```

- 示例里的 `115 网盘` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- 115 是中国大陆服务，**一般设为直连**；在海外使用时可指向中国大陆节点。
- 上传走阿里云 OSS 上 115 自己的存储桶 `fhnfile.oss-cn-shenzhen.aliyuncs.com`，只收这个主机，不收 `aliyuncs.com`。

## 数据来源

- 社区工具：[ChenyangGao/p115client](https://github.com/ChenyangGao/p115client/blob/main/p115client/client.py)（目前最完整的 115 接口封装，`webapi`、`proapi`、`passportapi`、`uplb`、`clouddownload` 等接口主机都在 `115.com` 下）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/115)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/115)（上传用的 OSS 存储桶）
- 官方网页版：[115.com/](https://115.com/)（每周审计读取网页及其脚本里引用的域名）
