<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# PikPak

PikPak 网盘：网页版、App 与客户端接口、分享链接、离线下载与文件下载、缩略图和静态资源

| 项目 | 内容 |
| --- | --- |
| 分类 | 网盘 |
| 官网 | https://mypikpak.com |
| 探索时间 | 2026-12-11（最近一次新增或重新探索来源与域名；每周自动审计的改动不算） |
| 源文件 | [`data/services/pikpak.txt`](../../../data/services/pikpak.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN-SUFFIX | 8 |
| PROCESS-NAME | 1 |
| **合计** | **9** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [pikpak.yaml](./pikpak.yaml) | classical | 9 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pikpak/pikpak.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pikpak/pikpak.yaml) |
| [pikpak_domain.txt](./pikpak_domain.txt) | domain | 8 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pikpak/pikpak_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/pikpak/pikpak_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  pikpak:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pikpak/pikpak.yaml
    path: ./rules/pikpak.yaml
    interval: 86400

rules:
  - RULE-SET,pikpak,PikPak
```

追求匹配性能时，可改用分开的 domain 规则集（注意：会少掉进程规则）：

```yaml
rule-providers:
  pikpak-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/pikpak/pikpak_domain.txt
    path: ./rules/pikpak_domain.txt
    interval: 86400

rules:
  - RULE-SET,pikpak-domain,PikPak
```

- 示例里的 `PikPak` 是策略组名，请换成你配置里实际的策略组（或 `PROXY`、`DIRECT` 等）。
- 国内网络访问 `raw.githubusercontent.com` 不稳定时，把链接换成上表的 jsDelivr 链接；jsDelivr 有缓存，规则更新后要晚一些才能拿到。

## 注意事项

- PikPak 在中国大陆无法直连，**需要走代理**。文件下载走 `mypikpak.com` / `mypikpak.net` 下的下载主机，流量较大，可以单独指向不限流量的节点。
- 不收其他规则里的迅雷 `sandai.net` 主机（`hub5*.sandai.net` 等）：那是迅雷自己的 P2P 索引服务，迅雷国内用户也在用，放进 PikPak 规则会把迅雷流量也带进代理。
- 不收 Sentry 错误上报主机（第三方服务）。

## 数据来源

- 社区工具：[rclone PikPak 后端](https://github.com/rclone/rclone/blob/master/backend/pikpak/pikpak.go)（`user.mypikpak.com` 登录、`api-drive.mypikpak.com` 文件接口、`idx.shub.mypikpak.com`）、[OpenList PikPak 驱动](https://github.com/OpenListTeam/OpenList/blob/main/drivers/pikpak/util.go)（`*.mypikpak.net` 接口与 Android 包名 com.pikcloud.pikpak）、[Quan666/PikPakAPI](https://github.com/Quan666/PikPakAPI)
- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/pikpak)
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/PikPak)、[SukkaW/Surge](https://github.com/SukkaW/Surge/blob/master/Source/non_ip/domestic.ts)（交叉核对）
- 官方网页版：[mypikpak.com/drive/](https://mypikpak.com/drive/)（每周审计读取网页及其脚本里引用的域名）
