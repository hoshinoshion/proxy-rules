<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# YY 直播

YY 直播（yy.com，2021 年起归百度）：网页、App 接口、直播流与静态资源，含多玩游戏网

| 项目 | 内容 |
| --- | --- |
| 分类 | 直播 |
| 官网 | https://www.yy.com |
| 探索时间 | 2026-12-15 |
| 被包含于 | [国内流媒体](../streaming-cn/) |
| 源文件 | [`data/services/yy.txt`](../../../data/services/yy.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 3 |
| DOMAIN-SUFFIX | 5 |
| PROCESS-NAME | 1 |
| **合计** | **9** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [yy.yaml](./yy.yaml) | classical | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yy/yy.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/yy/yy.yaml) |
| [yy_domain.txt](./yy_domain.txt) | domain | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yy/yy_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/yy/yy_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  yy:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yy/yy.yaml
    path: ./rules/yy.yaml
    interval: 86400

rules:
  - RULE-SET,yy,YY Live
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  yy-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/yy/yy_domain.txt
    path: ./rules/yy_domain.txt
    interval: 86400

rules:
  - RULE-SET,yy-domain,YY Live
```

- 示例里的 `YY Live` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内流媒体 规则建议设为 `DIRECT`，本规则要走别的策略时，必须写在 国内流媒体 之前，否则会被它先匹配。

## 注意事项

- YY 直播是国内服务，**一般设为直连**；身在海外、看直播卡顿或遇到地区限制时，把本规则指向回国节点。
- 虎牙原属同一集团，见[虎牙](../huya/)规则；BIGO LIVE 也属欢聚集团（JOYY），见 [BIGO LIVE](../bigo-live/) 规则。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/yy)
- [AdGuard 屏蔽服务列表](https://github.com/AdguardTeam/HostlistsRegistry/blob/main/assets/services.json)（`yy`）
- 社区工具：[wbt5/real-url](https://github.com/wbt5/real-url/blob/master/yy.py)（YY 直播源）
- 官方网页版：[www.yy.com/](https://www.yy.com/)
