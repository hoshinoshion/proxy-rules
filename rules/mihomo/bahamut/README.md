<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 巴哈姆特

巴哈姆特电玩资讯站（论坛、哈拉区、GNN 新闻）与动画疯：网页、App 接口与视频 CDN

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.gamer.com.tw |
| 探索时间 | 2026-12-09（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/bahamut.txt`](../../../data/services/bahamut.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 2 |
| **合计** | **8** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [bahamut.yaml](./bahamut.yaml) | classical | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bahamut/bahamut.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bahamut/bahamut.yaml) |
| [bahamut_domain.txt](./bahamut_domain.txt) | domain | 6 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bahamut/bahamut_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/bahamut/bahamut_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  bahamut:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bahamut/bahamut.yaml
    path: ./rules/bahamut.yaml
    interval: 86400

rules:
  - RULE-SET,bahamut,巴哈姆特
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  bahamut-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/bahamut/bahamut_domain.txt
    path: ./rules/bahamut_domain.txt
    interval: 86400

rules:
  - RULE-SET,bahamut-domain,巴哈姆特
```

- 示例里的 `巴哈姆特` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- **动画疯只允许台湾 IP 观看**，请把本规则指向台湾节点。巴哈姆特论坛本身没有地区限制，跟着走台湾节点也不影响。
- 动画疯的视频走 Akamai（`bahamut.akamaized.net`）。其他规则仓库里的 HiNet CDN 主机 `gamer-cds.cdn.hinet.net`、`gamer2-cds.cdn.hinet.net` 已经不存在（2026-12 海外和国内 DNS 都确认 NXDOMAIN），没有收录；也不收 `hinet.net` 整个域名（那是中华电信的网域，有大量与巴哈姆特无关的网站）。
- `viblast.com` 是动画疯播放器（Viblast Player）的授权验证服务，第三方公司提供，用到它的网站很少，一并收录以免播放器报错。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/bahamut)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Bahamut)（人工筛选，未收 `hinet.net`、`digicert.com`、`gvt1.com` 等共用域名）
- [ACL4SSR](https://github.com/ACL4SSR/ACL4SSR/blob/master/Clash/Ruleset/Bahamut.list)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/stream.ts)（交叉核对）
- 社区工具：[miyouzi/aniGamerPlus](https://github.com/miyouzi/aniGamerPlus)（动画疯下载器，用到的 API 与视频主机）
