# v2ray-agent

## 安卓 sing-box 配置导出

本分支 `fix/android-telegram` 基于 [mack-a v3.6.2](https://github.com/mack-a/v2ray-agent/commit/b66eb9bb8d686e9acd3ff59f7b38666254825478)。以下菜单适用于八合一脚本版。脚本更新和配置模板都从本分支拉取，内核及规则库仍由各自项目提供。

1. **VPS 已有正常节点**。先备份现有配置。已安装本分支的用户可用 `vasma` 选择 `17`，再运行 `vasma`。从原版切换时，请用下方的「安装脚本版」命令打开本分支菜单。仅导出请跳过安装步骤。
2. **新 VPS**。在下方命令打开的菜单选 `3 一键无域名Reality`，再选 `1 Xray-core` 或 `2 sing-box`。按提示配置 REALITY 目标站点和 SNI，无需自有域名。选项 3 会重装服务、处理已有订阅并可能停用 Nginx。已有节点请勿为导出而重装。
3. 运行 `vasma`，选 `7 用户管理 → 7 导出安卓 sing-box 配置`，选择账号。用 SFTP 下载提示路径中的 `android.json`，在安卓 sing-box 中添加本地配置，选择文件并启动 VPN。文件含凭据，请勿公开。此操作只在 VPS 上生成文件，无需开通订阅。仅支持有 sing-box 节点输出的协议，推荐 VLESS REALITY Vision。仓库里的模板缺少个人节点，不能单独使用。
4. 如需更新已有 HTTPS 订阅，选择 `7 → 6` 重新生成并在客户端刷新。`7 → 2` 仅查看订阅。已导入的本地文件需要重新导出并导入。

### 两台 VPS 分别用于 Telegram 和其他应用

若另一台服务器上的 HY2 已能通话，可下载 [sing-box-dual-route.html](documents/sing-box-dual-route.html) 并用本机浏览器打开。页面仅在本地处理配置，支持断网使用。选择上一步的 `android.json` 和第二台的 sing-box JSON，也可在第二项粘贴 HY2 分享链接。只使用自己信任的文件和服务器。复杂节点建议提供独立的原生 HY2 出站，工具不处理需要外部文件或其他出站的节点。

把生成的 `android-hy2.json` 作为新配置导入手机。在规则模式下，「Telegram」组默认使用「HY2 · 通话线路」，包含匹配的消息、文件和通话。可选让「语音通话」组也走 HY2。其他分组和 DNS 延用原配置。切换「Telegram」组回「手动切换」即可对照原线路。如需回退，直接启用原配置。两台服务器的凭据都在生成的文件里，请勿上传到仓库或公开分享。

### 分流与通话

默认规则模式下，局域网直连。Telegram 按应用包名、域名和 IP 优先走所选代理。WhatsApp、WhatsApp Business、Signal、Discord、Messenger 按包名及已列域名优先走代理。应用匹配覆盖该应用的全部公网流量，依赖安卓客户端能识别包名。其余国内域名和中国大陆 IP 直连，海外与未命中流量默认走手动选择的节点。保留广告过滤，取消全局 STUN 拦截，VLESS Vision 使用 XUDP。

首次启动需联网下载规则集。请先选定可用节点，再分别通过 Wi-Fi 和移动数据测试一对一通话。若仍卡在连接中，可将 Telegram 隐私与安全里的通话点对点设置临时改为「无人」后复测。此设置让通话经 Telegram 中继，可能增加延迟。

开发检查可在仓库根目录运行 `python3 tests/test_sing_box.py -v`，需要 Bash 和 jq。将 sing-box 加入 PATH 或通过 `SING_BOX` 指定可执行文件以检查生成的配置。

- [感谢 JetBrains 提供的非商业开源软件开发授权](https://www.jetbrains.com/?from=v2ray-agent)


[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Telegram Channel](https://img.shields.io/badge/Telegram-Channel-blue)](https://t.me/v2rayAgentChannel)
[![Telegram Group](https://img.shields.io/badge/Telegram-Group-blue)](https://t.me/technologyshare)
[![Official Website](https://img.shields.io/badge/Website-v2ray--agent.com-blue)](https://www.v2ray-agent.com/)
[![English Version](https://img.shields.io/badge/English-Version-blue)](documents/en/README_EN.md)

基于 Bash 的 Xray-core / sing-box 安装与管理脚本，支持普通主机部署和 Docker Reality 独立部署。

## 功能

*   **多核心支持:** 支持 Xray-core 和 sing-box，可按需安装单核心或组合使用.
*   **多协议支持:** 支持 VLESS（TLS、Reality、XHTTP）、VMess、Trojan、Hysteria2、Tuic、NaiveProxy、AnyTLS，以及独立 SOCKS5 入站.
*   **TLS 与 Reality:** TLS 协议可通过 acme.sh 自动申请和续订证书；Reality 支持无域名部署.
*   **易于管理:** 提供菜单管理用户、配置、核心版本、日志和证书，并支持二维码及客户端节点信息输出.
*   **订阅支持:** 生成和管理订阅链接，支持远程订阅配置.
*   **分流管理:** 提供 WARP/WireGuard（IPv4/IPv6）、IPv6、SOCKS5、DNS、VMess+WS、SNI 反向代理等分流能力，可用于流媒体等场景.
*   **网络策略管理:** 支持 Hysteria2 端口跳跃、域名黑名单和 BT/P2P 下载限制.
*   **Docker Reality:** 无需域名即可通过 Docker 部署 VLESS-Reality，支持 Vision、XHTTP 或同时启用两种模式，并提供交互式和命令行参数模式.
*   **更多内容请访问[官方网站](https://www.v2ray-agent.com/categories/jiao-cheng)、[备用](https://www.592083.com/categories/jiao-cheng)、[X](https://x.com/v2rayagent)**

## 环境要求

*   **脚本版:** Linux、root 权限，支持 CentOS、Debian、Ubuntu 和 Alpine；支持 amd64/x86_64、arm64/aarch64.
*   **Docker Reality:** Linux、root 或 sudo 权限，以及正在运行的 Docker；脚本可在交互模式下提示安装 Docker.

## 快速开始

### 安装脚本版

```
cd "$HOME" && tmp=$(mktemp) && wget -O "$tmp" "https://raw.githubusercontent.com/ovslly/v2ray-agent/fix/android-telegram/install.sh" && bash -n "$tmp" && chmod 700 "$tmp" && mv -b "$tmp" install.sh && bash install.sh
```

### 使用

安装后，运行以下命令可再次打开管理菜单:

```
vasma
```

### 安装Docker版
```
wget -P /root -N "https://raw.githubusercontent.com/ovslly/v2ray-agent/fix/android-telegram/shell/docker_reality.sh" && chmod 700 /root/docker_reality.sh && /root/docker_reality.sh
```

### 使用 

* [Docker Reality 使用说明](https://www.v2ray-agent.com/archives/019e1b57-92b3-70ab-8919-cdf8c0bb4fe9)
 
安装后，运行以下命令可再次打开管理菜单:

```
vasmad
```

## 文档和指南

*   [SOCKS5 入站与分流出站：简明教程](https://www.v2ray-agent.com/archives/01a1b212-d16c-743c-a4b1-d6150a948bda)

*   [八合一脚本从入门到精通](https://www.v2ray-agent.com/archives/1710141233)
*   [脚本快速搭建教程](https://www.v2ray-agent.com/archives/1682491479771)
*   [脚本使用注意事项](https://www.v2ray-agent.com/archives/1679931532764)
*   [脚本异常处理](https://www.v2ray-agent.com/archives/1684115970026)   
*   [VPS选购攻略](https://www.v2ray-agent.com/archives/1679975663984)
*   [垃圾VPS大救星，hysteria2最新协议一键搭建](https://www.v2ray-agent.com/archives/1697162969693)
*   [RackNerd低价 联通AS4837套餐，年付10美起](https://www.v2ray-agent.com/archives/racknerdtao-can-zheng-li-nian-fu-10mei-yuan)
*   [搬瓦工优质套餐推荐](https://www.v2ray-agent.com/archives/2023nian-ban-wa-gong-ji-fang-tui-jian)
*   [DMIT优质套餐推荐](https://www.v2ray-agent.com/archives/1679159868033)

## 社区与支持

*   **Telegram:** [频道](https://t.me/v2rayAgentChannel) | [群组](https://t.me/technologyshare)
*   **网站:** [官网](https://www.v2ray-agent.com/) | [备用](https://www.592083.xyz/)
*   **反馈:** [提交 issue](https://github.com/mack-a/v2ray-agent/issues)
*   **X:** [链接](https://x.com/v2rayagent)

## 捐赠

感谢您对开源项目的关注和支持。如果您觉得这个项目对您有帮助，欢迎通过以下方式进行捐赠。

*   [购买VPS捐赠](https://www.v2ray-agent.com/categories/vps)
*   [通过虚拟币向我捐赠](https://www.v2ray-agent.com/1679123834836)

## 许可证

本项根据 [AGPL-3.0 许可证](LICENSE) 授权.
