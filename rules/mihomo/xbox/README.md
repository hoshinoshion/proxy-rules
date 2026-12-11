<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# Xbox

Xbox 网络（Xbox Live）：登录、好友与成就、多人联机服务、Xbox 商店、Game Pass、Xbox 云游戏、Xbox App 与 Xbox 官网

| 项目 | 内容 |
| --- | --- |
| 分类 | 游戏 |
| 官网 | https://www.xbox.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Microsoft](../microsoft/) |
| 源文件 | [`data/services/xbox.txt`](../../../data/services/xbox.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 10 |
| **合计** | **13** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [xbox.yaml](./xbox.yaml) | classical | 13 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xbox/xbox.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/xbox/xbox.yaml) |
| [xbox_domain.txt](./xbox_domain.txt) | domain | 13 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xbox/xbox_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/xbox/xbox_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  xbox:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xbox/xbox.yaml
    path: ./rules/xbox.yaml
    interval: 86400

rules:
  - RULE-SET,xbox,Xbox
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  xbox-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/xbox/xbox_domain.txt
    path: ./rules/xbox_domain.txt
    interval: 86400

rules:
  - RULE-SET,xbox-domain,Xbox
```

- 示例里的 `Xbox` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Microsoft 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Microsoft 之前，否则会被它先匹配。

## 注意事项

- **看情况**：Xbox 网络在中国大陆一般能直连，但登录、好友列表常常加载慢或失败，这时把本规则指向代理。**Xbox 云游戏不对中国大陆开放**，要用必须走代理（选延迟低的节点，如香港不开放时选日本）。国行 Xbox 的 `xboxlive.cn` 在 [微软中国](../microsoft-cn/) 规则里。
- **游戏下载请直连**：游戏和 App 下载在 [Windows 更新与微软下载](../windows-update/) 规则里，它们也在 `xboxlive.com` 下，要把那条规则写在本规则**之前**，否则下载也会走代理。本规则已被 [Microsoft](../microsoft/) 合集包含。
- 只收 Xbox 平台本身，不收微软旗下的游戏工作室和发行商（Minecraft / Mojang、动视暴雪、Bethesda 等，它们有自己的服务器，以后单独做规则），也不收 PlayFab（很多第三方游戏共用的游戏后端）。多人联机时玩家之间直接连接的流量没有域名，无法用本规则匹配。

## 数据来源

- 官方：[Windows 11 非企业版连接端点](https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions)（「Xbox Live」一节）
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/xbox)（不收其 include 的 bethesda、forza、mojang 和品牌保护域名）、[AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`xboxlive`）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Xbox)（交叉核对）
- 官方网页版：[www.xbox.com](https://www.xbox.com/)（每周审计读取网页及其脚本里引用的域名）
