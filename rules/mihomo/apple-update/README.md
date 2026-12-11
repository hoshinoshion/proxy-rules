<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Apple 系统更新与下载

iOS / iPadOS / macOS 等系统更新、恢复与激活，App Store 的 App 下载，内容缓存、测试版、诊断与开发者下载

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://support.apple.com/en-us/101555 |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/apple-update.txt`](../../../data/services/apple-update.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 44 |
| **合计** | **44** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [apple-update.yaml](./apple-update.yaml) | classical | 44 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-update/apple-update.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-update/apple-update.yaml) |
| [apple-update_domain.txt](./apple-update_domain.txt) | domain | 44 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-update/apple-update_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-update/apple-update_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  apple-update:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-update/apple-update.yaml
    path: ./rules/apple-update.yaml
    interval: 86400

rules:
  - RULE-SET,apple-update,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  apple-update-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-update/apple-update_domain.txt
    path: ./rules/apple-update_domain.txt
    interval: 86400

rules:
  - RULE-SET,apple-update-domain,DIRECT
```

- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Apple 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Apple 之前即可。

## 注意事项

- **建议直连**：Apple 的下载 CDN 在国内有大量节点（国内运营商机房和 Apple 自建节点），直连最快；走代理反而慢，还会白白消耗代理流量。系统更新、App Store 下载的 App 与 TestFlight 测试版安装包都在这里。
- 本规则已被 [Apple](../apple/) 合集包含。你把整个 Apple 合集指向代理时，可以把本规则单独写在前面并设为直连。
- 只收具体主机，没有收整个 `cdn-apple.com`、`aaplimg.com`（Apple 的其他服务也在用），它们在 Apple 合集里。

## 数据来源

- 官方：Apple [在企业网络中使用 Apple 产品](https://support.apple.com/en-us/101555)（「设备设置」「软件更新」「App 和其他内容」「运营商更新」「内容缓存」「测试版更新」「Apple 诊断」各节）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/apple-update)
- 国内 CDN：[felixonmars/dnsmasq-china-list](https://github.com/felixonmars/dnsmasq-china-list/blob/master/apple.china.conf)（在国内有节点的 Apple 主机，交叉核对）
