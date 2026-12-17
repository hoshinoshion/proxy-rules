<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 网易 CC 直播

网易旗下的游戏直播平台 CC 直播（cc.163.com）：网页与 App 接口

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://cc.163.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [国内流媒体](../streaming-cn/) |
| 源文件 | [`data/services/cc-live.txt`](../../../data/services/cc-live.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 1 |
| DOMAIN-SUFFIX | 1 |
| PROCESS-NAME | 1 |
| **合计** | **3** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [cc-live.list](./cc-live.list) | RULE-SET | 3 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/cc-live/cc-live.list) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/surge/cc-live/cc-live.list) |

## 使用

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/surge/cc-live/cc-live.list,网易 CC 直播
```

- 示例里的 `网易 CC 直播` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内流媒体 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 国内流媒体 之前，否则会被它先匹配。

## 注意事项

- CC 直播是国内服务，**一般设为直连**；身在海外、看直播卡顿或遇到地区限制时，把本规则指向回国节点。
- 只收 `cc.163.com`，不收网易各产品共用的 `163.com`、`126.net`、`netease.com`。

## 数据来源

- 社区工具：[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/cc.py)（CC 直播源）
- 官方网页版：[cc.163.com/](https://cc.163.com/)
