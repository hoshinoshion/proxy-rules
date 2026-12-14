<!-- 本文件由 scripts/build.py 自动生成，请勿手动编辑，修改 data/services/ 下的源文件 -->

# 加密货币交易所和钱包

加密货币交易所（币安、OKX、Bybit、Coinbase、Kraken、Gate、HTX、KuCoin、Bitget、MEXC 等）、去中心化交易所（Uniswap、PancakeSwap、Hyperliquid、dYdX 等）、OpenSea、Polymarket、钱包（MetaMask、Trust Wallet、Phantom、OKX / Bitget 钱包、imToken、TokenPocket、Ledger、Trezor、OneKey、SafePal 等）、钱包连接与节点服务（WalletConnect / Reown、Infura 等），以及 RedotPay 等加密货币卡

| 项目 | 内容 |
| --- | --- |
| 分类 | 金融 |
| 官网 | https://www.binance.com |
| 探索时间 | 2026-12-14 |
| 建议策略 | `自建` |
| 源文件 | [`data/services/crypto.txt`](../../../data/services/crypto.txt) |

## 规则统计

| 类型 | 数量 |
| --- | --- |
| DOMAIN | 8 |
| DOMAIN-SUFFIX | 204 |
| **合计** | **212** |

## 文件

| 文件 | 类型 | 条数 | 订阅链接 |
| --- | --- | --- | --- |
| [crypto.yaml](./crypto.yaml) | classical | 212 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/crypto/crypto.yaml) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/crypto/crypto.yaml) |
| [crypto_domain.txt](./crypto_domain.txt) | domain | 212 | [GitHub](https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/crypto/crypto_domain.txt) · [jsDelivr](https://cdn.jsdelivr.net/gh/hoshinoshion/proxy-rules@main/rules/mihomo/crypto/crypto_domain.txt) |

## 使用

推荐用 classical 规则集，一个文件包含全部规则：

```yaml
rule-providers:
  crypto:
    type: http
    behavior: classical
    format: yaml
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/crypto/crypto.yaml
    path: ./rules/crypto.yaml
    interval: 86400

rules:
  - RULE-SET,crypto,自建
```

追求匹配性能时，可改用分开的 domain 规则集：

```yaml
rule-providers:
  crypto-domain:
    type: http
    behavior: domain
    format: text
    url: https://raw.githubusercontent.com/hoshinoshion/proxy-rules/main/rules/mihomo/crypto/crypto_domain.txt
    path: ./rules/crypto_domain.txt
    interval: 86400

rules:
  - RULE-SET,crypto-domain,自建
```


## 注意事项

- **为什么单独做**：交易所会按登录 IP 做风控和地区判断，机场的共享 IP 容易被判为高风险、触发验证或冻结；部分机场的使用条款也禁止访问交易所。**建议固定用同一个自建节点**，并确认节点所在地区在交易所的服务范围内（如币安不服务美国、OKX 不服务美国等地区）。示例里的策略组 `自建` 换成你自己指向自建服务器的策略组。
- 只收交易和钱包要用到的域名；不收行情与数据网站（CoinGecko、CoinMarketCap 等）、新闻、区块浏览器、各公链基金会官网和借贷协议，这些不涉及账号风控。
- 交易所 App 会访问几十个备用域名（如币安的 `binancezh.*`、Bybit 的 `byapis.com` 等），按 v2fly 整组收录；也收了少数挂在第三方服务下、但只属于该交易所的主机（如 Bybit 在 Zendesk 的帮助中心）。

## 数据来源

- [v2fly/domain-list-community](https://github.com/v2fly/domain-list-community/blob/master/data/category-cryptocurrency)（`category-cryptocurrency`，人工去掉行情、新闻、浏览器与基金会网站）
- [blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Surge/Crypto)（`Crypto`，补充 v2fly 未收录的钱包与交易所）
