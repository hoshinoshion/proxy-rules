<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Perplexity

Perplexity 网页版、App、桌面版、Comet 浏览器的 Perplexity 功能、Perplexity Computer、Sonar API（api.perplexity.ai）与文件上传 / 图片 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | AI |
| 官网 | https://www.perplexity.ai |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/perplexity.txt`](../../../data/services/perplexity.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 2 |
| DOMAIN-SUFFIX | 3 |
| PROCESS-NAME | 3 |
| **合计** | **8** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [perplexity.yaml](./perplexity.yaml) | classical | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/perplexity/perplexity.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/perplexity/perplexity.yaml) |
| [perplexity_domain.txt](./perplexity_domain.txt) | domain | 5 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/perplexity/perplexity_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/perplexity/perplexity_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  perplexity:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/perplexity/perplexity.yaml
    path: ./rules/perplexity.yaml
    interval: 86400

rules:
  - RULE-SET,perplexity,Perplexity
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  perplexity-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/perplexity/perplexity_domain.txt
    path: ./rules/perplexity_domain.txt
    interval: 86400

rules:
  - RULE-SET,perplexity-domain,Perplexity
```

- 示例里的 `Perplexity` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- Perplexity 在中国大陆无法直连，请把本规则指向代理节点；Pro 订阅价格和部分功能按访问时的 IP 判断地区。
- 收录了 Perplexity 专用的第三方存储主机（Cloudinary 上的 `pplx-res.cloudinary.com`、AWS S3 上的 `ppl-ai-file-upload.s3.amazonaws.com`），只匹配这两个主机，不影响其他网站的 Cloudinary / S3 资源。
- 进程规则只收 Perplexity 桌面版和安卓版，**不收 Comet 浏览器**：浏览器的全部网页流量都会被它带走。Comet 里的 Perplexity 功能走 `perplexity.ai`，靠域名匹配就够了。没有 IP 规则：Perplexity 在 Cloudflare 和 AWS 上，没有专用 IP 段。

## 数据来源

- 官方开源客户端：[perplexityai/perplexity-py](https://github.com/perplexityai/perplexity-py/blob/main/src/perplexity/_client.py)（`api.perplexity.ai`）
- 官方：[Perplexity 帮助中心](https://www.perplexity.ai/help-center/en/articles/14092010-configuring-network-firewall-policy-for-computer)、[API 文档](https://docs.perplexity.ai/)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/perplexity)
- [VPSDance/ai-proxy-rules](https://github.com/VPSDance/ai-proxy-rules/blob/main/rules/surge/perplexity.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/ai.conf)、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（交叉核对）
- 官方网页版：[www.perplexity.ai](https://www.perplexity.ai/)（每周审计读取网页及其脚本里引用的域名）
