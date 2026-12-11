<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Threads

Threads 网页与客户端

| 项目 | 内容 |
| --- | --- |
| 分类 | 社交 |
| 官网 | https://www.threads.com |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Meta](../meta/) |
| 源文件 | [`data/services/threads.txt`](../../../data/services/threads.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| PROCESS-NAME | 1 |
| **合计** | **3** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [threads.yaml](./threads.yaml) | classical | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/threads/threads.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/threads/threads.yaml) |
| [threads_domain.txt](./threads_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/threads/threads_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/threads/threads_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  threads:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/threads/threads.yaml
    path: ./rules/threads.yaml
    interval: 86400

rules:
  - RULE-SET,threads,Threads
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  threads-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/threads/threads_domain.txt
    path: ./rules/threads_domain.txt
    interval: 86400

rules:
  - RULE-SET,threads-domain,Threads
```

- 示例里的 `Threads` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Meta 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Meta 之前即可。

## 注意事项

- Threads 的图片和视频走 Instagram 的 `cdninstagram.com` 与 Facebook 的 `fbcdn.net`，登录也依赖 Instagram 账号；只用本规则时请同时添加 Instagram、Facebook 规则，或使用 Meta 合集。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/threads)
- 官方网页版：[www.threads.com/](https://www.threads.com/)（每周审计读取网页及其脚本里引用的域名）
