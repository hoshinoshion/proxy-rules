<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Qobuz

高解析度音乐流媒体与下载商店 Qobuz：网页版、App 接口与静态资源

| 项目 | 内容 |
| --- | --- |
| 分类 | 音乐 |
| 官网 | https://www.qobuz.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/qobuz.txt`](../../../data/services/qobuz.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 2 |
| PROCESS-NAME | 1 |
| **合计** | **3** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [qobuz.yaml](./qobuz.yaml) | classical | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/qobuz/qobuz.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/qobuz/qobuz.yaml) |
| [qobuz_domain.txt](./qobuz_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/qobuz/qobuz_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/qobuz/qobuz_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  qobuz:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/qobuz/qobuz.yaml
    path: ./rules/qobuz.yaml
    interval: 86400

rules:
  - RULE-SET,qobuz,Qobuz
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  qobuz-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/qobuz/qobuz_domain.txt
    path: ./rules/qobuz_domain.txt
    interval: 86400

rules:
  - RULE-SET,qobuz-domain,Qobuz
```

- 示例里的 `Qobuz` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **请把本规则指向 Qobuz 提供服务的国家的节点**，最好是你账号注册的国家：Qobuz 按国家开通（2026-12 共 27 个：美国、加拿大、墨西哥、巴西、阿根廷、智利、哥伦比亚、日本、澳大利亚、新西兰和欧洲多数国家），不在列表里的地区（包括中国大陆、香港、台湾）无法使用。
- 其他规则仓库里的 `static-qobuz.com` 2026-12 已经不存在（海外和国内 DNS 都是 NXDOMAIN），没有收录。
- 音频文件的地址由 `www.qobuz.com` 的接口按次签发，地区限制在接口上判断。
- 不收 `qobuz.fr`、`qobuz.de` 等各国品牌保护域名和 `cobuz.fr` 之类的拼写变体（只跳转到主站）。

## 数据来源

- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Qobuz)（不收品牌保护域名和拼写变体）、[ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Qobuz.list)（交叉核对）
- 社区工具：[nathom/streamrip](https://github.com/nathom/streamrip/blob/dev/streamrip/client/qobuz.py)、[vitiko98/qobuz-dl](https://github.com/vitiko98/qobuz-dl/blob/master/qobuz_dl/qopy.py)（Qobuz 下载器，用到的接口 `www.qobuz.com/api.json` 与网页播放器 `play.qobuz.com`）
- 官方：[Qobuz 帮助中心：可用国家](https://help.qobuz.com/en/articles/10128-where-is-qobuz-available)
- 官方网页版：[play.qobuz.com/](https://play.qobuz.com/)（每周审计读取网页及其脚本里引用的域名）
