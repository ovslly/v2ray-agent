# Android sing-box 分流版

此分支基于 [mack-a/v2ray-agent](https://github.com/mack-a/v2ray-agent) 的 v3.4.14。安装脚本、菜单自更新、订阅模板和站点素材均来自 `ovslly/v2ray-agent` 的 `fix/android-telegram` 分支。内核、规则集、系统软件包和第三方工具仍有各自的下载源。

## 新 VPS 安装

以 root 登录 Linux 主机。先确认主目录没有其他同名脚本。执行以下命令会下载脚本、检查 Bash 语法并打开菜单。

```bash
cd "$HOME" && test ! -e install.sh &&
  wget -O install.sh https://raw.githubusercontent.com/ovslly/v2ray-agent/fix/android-telegram/install.sh &&
  bash -n install.sh && chmod 700 install.sh && bash install.sh
```

安装后用 `vasma` 打开菜单。第 17 项只更新本分支脚本，模板更新需要重新生成订阅。保留本分支名称，避免已安装的脚本找不到更新地址。

## 已有节点

旧版 `vasma` 的更新项仍指向上游。已有节点可先在单独的工作目录中离线生成客户端配置，避免覆盖已有安装。不要将节点文件、二维码或订阅链接提交到仓库。

1. 进入此分支的仓库目录。准备一份脚本生成的节点数组，例如 VPS 上的 `/etc/v2ray-agent/subscribe_local/sing-box/<账号>`。只有完整节点数组可以用作输入。
2. 运行以下命令，新文件保存在当前目录。需要 Bash 和 jq，生成过程无需联网或 root 权限。

```bash
umask 077
bash install.sh --render-sing-box nodes.json > android-test.json
```

3. 命令成功后，安全传输到手机并导入为新的本地配置。原配置保留用于对比和回退。测试文件包含节点凭据。
4. 使用本分支的在线订阅时，在 `vasma` 中依次选「7 用户管理」和「2 查看订阅」。保留原 Salt 可沿用原地址。刷新手机上的 `/s/sing-box/` 完整订阅。`/s/sing-box_profiles/` 只含节点。缺少域名证书时优先用离线文件，避免用明文 HTTP 传输凭据。

## 分流和通话测试

- 选择「规则」模式。「手动切换」选择目标 VPS，「本地直连」保持 direct，「Telegram」默认跟随手动选择。
- 私网直连。Telegram 官方 Android 包名、官网版包名和 Telegram 域名及 IP 优先于 STUN 拦截。其他应用的拦截规则保留。国内域名和国内 IP 按规则直连，未匹配的公网连接交给「手动切换」。节点域名用国内 DNS 启动解析，默认查询通过代理。
- Google Play 版 sing-box 对应用识别有限制，详见 [Android 支持说明](https://sing-box.sagernet.org/en/docs/clients/android/features/)。无法识别包名时主要靠域名和 IP，点对点通话的对方地址可能不在 Telegram 规则集中。
- 保持同一个节点、网络和联系人，对比两份配置。若仍卡在连接中，可单独测试 Telegram 设置中的「隐私与安全 → 通话 → 点对点 → 从不」。这会改用 Telegram 中继。
- 测试命令为 `python3 tests/test_sing_box.py -v`。可用环境变量 `SING_BOX` 指定内核绝对路径，未安装内核时只跳过内核校验。

---

# Xray-core/sing-box 一键脚本快速安装

- [感谢 JetBrains 提供的非商业开源软件开发授权](https://www.jetbrains.com/?from=v2ray-agent)
- [Thanks for non-commercial open source development authorization by JetBrains](https://www.jetbrains.com/?from=v2ray-agent)

- [Upstream English documentation](https://github.com/mack-a/v2ray-agent/blob/master/documents/en/README_EN.md)
- [VPS选购攻略，避坑指南](https://www.592083.xyz/archives/1679975663984)
- [TG频道](https://t.me/v2rayAgentChannel)、[TG群组](https://t.me/technologyshare)、[官方网站](https://www.592083.xyz/)
- [RackNerd低价AS4837套餐，年付10美起](https://www.592083.xyz/archives/racknerdtao-can-zheng-li-nian-fu-10mei-yuan)
- [传家宝级别搬瓦工（GIA、软银），强烈推荐](https://bandwagonhost.com/aff.php?aff=64917&pid=94)
- 终极套餐搬瓦工（GIA、软银、CMI），强烈推荐。[THE PLAN v1](https://bandwagonhost.com/aff.php?aff=64917&pid=144)、[THE PLAN v2](https://bandwagonhost.com/aff.php?aff=64917&pid=131)

- **请给个⭐支持一下**

# 一、项目介绍

## 核心

- Xray-core
- sing-box

## 协议

> 以下均使用TLS，支持多种协议组合

- VLESS(Reality、Vision(TCP)、WS、gRPC、XHTTP)
- VMess(TCP、WS、HTTPUpgrade)
- Trojan(TCP、gRPC)
- Hysteria2(sing-box)
- Tuic(sing-box)
- NaiveProxy(sing-box)

## 功能

- 支持不同核心之间的配置读取
- 支持个性化安装单个协议
- [支持无域名版本的VLESS Reality搭建](https://www.592083.xyz/archives/1708584312877)
- [支持多种分流用于解锁（wireguard、IPv6、Socks5、DNS、VMess(ws)、SNI反向代理）](https://www.592083.xyz/archives/ba-he-yi-jiao-ben-yu-ming-fen-liu-jiao-cheng)
- [支持批量添加CDN节点并配合ClashMeta自动优选](https://www.592083.xyz/archives/1684858575649)
- 支持普通证书和通配符证书自动申请及更新
- [支持订阅以及多VPS组合订阅](https://www.592083.xyz/archives/1681804748677)
- 支持批量新增端口[仅支持Xray-core]
- 支持核心的升级以及回退
- 支持自主更换伪装站点
- 支持BT下载管理以及域名黑名单管理

# 二、使用指南

- [八合一脚本从入门到精通](https://www.592083.xyz/archives/1710141233)
- [脚本快速搭建教程](https://www.592083.xyz/archives/1682491479771)
- [垃圾VPS大救星，hysteria2最新协议一键搭建](https://www.592083.xyz/archives/1697162969693)
- [Tuic V5性能提升及使用方法](https://www.592083.xyz/archives/1687167522196)
- [Cloudflare优选IP、自动选择最快节点教程](https://www.592083.xyz/archives/1684858575649)
- [脚本使用注意事项](https://www.592083.xyz/archives/1679931532764)
- [脚本异常处理](https://www.592083.xyz/archives/1684115970026)

# 三、线路推荐

- [VPS选购指南,避坑指南](https://www.592083.xyz/archives/1679975663984)

## 1.高端

- [CN2 GIA](https://www.592083.xyz/tags/cn2-gia)
- [AS9929](https://www.592083.xyz/tags/as9929)
- [日本软银](https://www.592083.xyz/tags/ruan-yin)

## 2.性价比

- [AS4837](https://www.592083.xyz/tags/as4837)
- [CMI](https://www.592083.xyz/tags/cmi)

# 四、安装使用

使用本页顶部的「新 VPS 安装」命令。上游文档中的安装地址指向原版。

# 五、反馈和建议

- 提交[issue](https://github.com/mack-a/v2ray-agent/issues)、[加入](https://t.me/technologyshare)群聊

# 六、捐赠

- 感谢您对开源项目的关注和支持。如果您觉得这个项目对您有帮助，欢迎通过以下方式进行捐赠。

- [购买VPS捐赠](https://www.592083.xyz/categories/vps)

- [通过虚拟币向我捐赠](https://www.592083.xyz/1679123834836)

# 七、许可证

[AGPL-3.0](https://github.com/mack-a/v2ray-agent/blob/master/LICENSE)
