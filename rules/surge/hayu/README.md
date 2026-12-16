<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# hayu

NBC 环球旗下的真人秀流媒体 hayu：网页与 App 接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 流媒体 |
| 官网 | https://www.hayu.com |
| 探索时间 | 2026-12-16 |
| 被包含于 | [海外流媒体](../streaming-intl/) |
| 源文件 | [`data/services/hayu.txt`](../../../data/services/hayu.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 1 |
| **合计** | **1** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [hayu.list](./hayu.list) | RULE-SET | 1 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/hayu/hayu.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/hayu/hayu.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/hayu/hayu.list,hayu
```

- 示例里的 `hayu` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 已使用 海外流媒体 规则时无需再添加本规则；想让本规则单独走别的策略，把本规则写在 海外流媒体 之前。

## 注意事项

- **请把本规则指向 hayu 提供服务的地区的节点**：hayu 在英国、爱尔兰、澳大利亚、加拿大、北欧、部分欧洲国家和亚洲部分地区（如香港、新加坡、菲律宾）提供，按 IP 判断地区。
- 目前没有专门的规则仓库收录 hayu。2026-12-16 补查了官网、帮助中心和网页版脚本，没有发现 `hayu.com` 以外的自有域名。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/nbcuniversal)（只取 `hayu.com`）
- 官方网页版：[www.hayu.com/](https://www.hayu.com/)、[get.hayu.com/welcome](https://get.hayu.com/welcome)、[support.hayu.com/](https://support.hayu.com/)（并顺着页面链接读帮助、支持设备等子页面）；服务地区参考 [Wikipedia：Hayu](https://en.wikipedia.org/wiki/Hayu_(service))
