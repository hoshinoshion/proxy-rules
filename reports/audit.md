# 规则审计报告

<!-- 本文件由 scripts/audit.py 自动生成。方法说明见 docs/audit.md -->

## 概要

- 已写入本 PR加入：**1** 条（多来源一致，或单一来源但已验证归属）
- 单一来源、待你决定：**0** 条
- 域名已不存在、已写入本 PR删除：**3** 条
- 证书透明日志候选域名：0 个（只报告）
- 广告规则中上游已不再收录的条目：0 条（只报告）

## Facebook

**已写入本 PR删除**（两个 DNS 解析器复查均返回 NXDOMAIN，域名已不存在）：

- `domain,fbcdn-a.akamaihd.net`

## Netflix

**已写入本 PR加入**（只有一个来源收录，但已自动验证属于该服务）：

- `domain,e13252.dscg.akamaiedge.net`（v2fly；证书含 cast.netflix.com）

**已写入本 PR删除**（两个 DNS 解析器复查均返回 NXDOMAIN，域名已不存在）：

- `suffix,netflixdnstest0.com`

## Spotify

**已写入本 PR删除**（两个 DNS 解析器复查均返回 NXDOMAIN，域名已不存在）：

- `domain,spotify.map.fastlylb.net`

**DNS 异常，请人工确认**：

- `spotify-com.akamaized.net`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除

## 广告

**DNS 异常，请人工确认**：

- `ad.xiaomi.com`：本身解析不到（NXDOMAIN），但它是子域名后缀，下级域名可能仍在使用，未删除
