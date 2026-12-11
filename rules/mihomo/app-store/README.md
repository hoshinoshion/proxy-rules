<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# App Store

App Store 的商店页面、搜索、购买与 apps.apple.com 网页版（不含 App 下载）

| 项目 | 内容 |
| --- | --- |
| 分类 | 其他 |
| 官网 | https://apps.apple.com |
| 探索时间 | 2026-12-10（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 被包含于 | [Apple](../apple/) |
| 源文件 | [`data/services/app-store.txt`](../../../data/services/app-store.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 4 |
| DOMAIN-SUFFIX | 4 |
| DOMAIN-KEYWORD | 1 |
| **合计** | **9** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [app-store.yaml](./app-store.yaml) | classical | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/app-store/app-store.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/app-store/app-store.yaml) |
| [app-store_domain.txt](./app-store_domain.txt) | domain | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/app-store/app-store_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/app-store/app-store_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  app-store:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/app-store/app-store.yaml
    path: ./rules/app-store.yaml
    interval: 86400

rules:
  - RULE-SET,app-store,App Store
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉关键词规则）：

```yaml
rule-providers:
  app-store-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/app-store/app-store_domain.txt
    path: ./rules/app-store_domain.txt
    interval: 86400

rules:
  - RULE-SET,app-store-domain,App Store
```

- 示例里的 `App Store` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。
- Apple 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 Apple 之前，否则会被它先匹配。

## 注意事项

- **看情况选择直连或代理**：商店里能看到哪些 App、价格多少看的是 Apple 账号的地区，不看 IP。国区账号直连即可；切到美区、日区等外区账号时，直连有时商店页面加载慢、搜索或购买报错，这时把本规则指向代理会更稳定。
- **App 下载不在本规则里**：安装包从 Apple 在国内也有节点的下载 CDN 下载（`iosapps.itunes.apple.com` 等），收在 [Apple 系统更新与下载](../apple-update/) 规则里，直连最快。图标、截图（`mzstatic.com`）在 Apple 合集里。
- 本规则已被 [Apple](../apple/) 合集包含。想让商店走代理时，把本规则写在 Apple 合集**之前**。没有收整个 `itunes.apple.com`（那里还有 Apple Music、Apple TV 的接口），只收商店用到的主机。

## 数据来源

- 官方：Apple [在企业网络中使用 Apple 产品](https://support.apple.com/en-us/101555)（「App 和其他内容」一节）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/AppStore)、[v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/itunes)（交叉核对）
- 官方网页版：[apps.apple.com](https://apps.apple.com/)（每周审计读取网页及其脚本里引用的域名）
