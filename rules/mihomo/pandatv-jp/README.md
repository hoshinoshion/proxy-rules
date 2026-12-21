<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# PandaTV（日本）

PandaTV 日本站 PandaTV K-girl（パンダTV）：网页版与移动网页版

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://www.pandalive.co.jp |
| 探索时间 | 2026-12-17 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/pandatv-jp.txt`](../../../data/services/pandatv-jp.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| **合计** | **2** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [pandatv-jp.yaml](./pandatv-jp.yaml) | classical | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pandatv-jp/pandatv-jp.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pandatv-jp/pandatv-jp.yaml) |
| [pandatv-jp_domain.txt](./pandatv-jp_domain.txt) | domain | 2 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pandatv-jp/pandatv-jp_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pandatv-jp/pandatv-jp_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  pandatv-jp:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pandatv-jp/pandatv-jp.yaml
    path: ./rules/pandatv-jp.yaml
    interval: 86400

rules:
  - RULE-SET,pandatv-jp,PandaTV（日本）
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  pandatv-jp-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pandatv-jp/pandatv-jp_domain.txt
    path: ./rules/pandatv-jp_domain.txt
    interval: 86400

rules:
  - RULE-SET,pandatv-jp-domain,PandaTV（日本）
```

- 示例里的 `PandaTV（日本）` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- 日本站由 PandaTV 的日本子公司 Hibikimedia 运营，2026-08-18 在 FANZA 内上线，用 FANZA（DMM）账号登录、用 DMM 点数付费。DMM 大部分服务只允许日本 IP，**建议把本规则和「DMM」（`dmm`）规则一起指向日本节点**。
- 本规则只含日本站自己的域名。日本站的图片等静态资源从韩国站的 `cdn.pandalive.co.kr` 加载，这类与韩国站共用的 CDN、接口留在「PandaTV（韩国）」（`pandatv`）规则里，跟着它走韩国节点。
- 2026-12-17 审计读取了日本站网页版的 40 个脚本，没有发现日本站专用的接口域名：接口、聊天与韩国站共用 `bktv.kr`。

## 数据来源

- 官方新闻稿：[FANZA 上线 PandaTV K-girl（value press）](https://www.value-press.com/pressrelease/378390)
- 官方网页版：[www.pandalive.co.jp/](https://www.pandalive.co.jp/)、[m.pandalive.co.jp/](https://m.pandalive.co.jp/)（并顺着页面链接读使用指南、常见问题等子页面）
