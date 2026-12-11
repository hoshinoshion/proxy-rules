<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Apple 推送通知

Apple 推送通知服务（APNs）：所有 App 的通知、iMessage / FaceTime 来电提醒、设备管理（MDM）指令

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://support.apple.com/en-us/102266 |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 建议策略 | `DIRECT` |
| 源文件 | [`data/services/apple-push.txt`](../../../data/services/apple-push.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 3 |
| **合计** | **4** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [apple-push.yaml](./apple-push.yaml) | classical | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-push/apple-push.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-push/apple-push.yaml) |
| [apple-push_domain.txt](./apple-push_domain.txt) | domain | 4 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-push/apple-push_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/apple-push/apple-push_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  apple-push:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-push/apple-push.yaml
    path: ./rules/apple-push.yaml
    interval: 86400

rules:
  - RULE-SET,apple-push,DIRECT
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  apple-push-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/apple-push/apple-push_domain.txt
    path: ./rules/apple-push_domain.txt
    interval: 86400

rules:
  - RULE-SET,apple-push-domain,DIRECT
```

- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- 已使用 Apple 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 Apple 之前即可。

## 注意事项

- **建议直连**：推送是一条一直保持的长连接（端口 5223，备用 443），走代理会因为节点切换、超时断线导致通知延迟或收不到。国内直连 APNs 很稳定。
- 推送服务器都在 Apple 的 `17.0.0.0/8` 网段里，按 IP 直接发起的连接只能靠 Apple 合集里的 IP 规则匹配，所以使用本规则时最好也使用 [Apple](../apple/) 合集（设为直连）。本规则已被 Apple 合集包含。你把整个 Apple 合集指向代理时，可以把本规则单独写在前面并设为直连。

## 数据来源

- 官方：Apple [在企业网络中使用 Apple 产品](https://support.apple.com/en-us/101555)（「设备管理」一节的 `*.push.apple.com`）、[如果 Apple 设备收不到推送通知](https://support.apple.com/en-us/102266)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/apple)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/apple_services.conf)（交叉核对）
