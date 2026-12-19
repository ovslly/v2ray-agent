# v2ray-agent

## Android sing-box profiles

Branch `fix/android-telegram` follows [mack-a v3.6.2](https://github.com/mack-a/v2ray-agent/commit/b66eb9bb8d686e9acd3ff59f7b38666254825478). The standard installer retrieves updates and profiles from this branch. Cores and rule sets come from their respective projects.

1. Back up existing server settings. If this branch is already installed, run `vasma`, select `17`, then reopen `vasma`. Use the installation command below to switch from upstream. Skip installation for working nodes.
2. On a fresh VPS, choose `3` and then `1` (Xray) or `2` (sing-box). Specify the REALITY target and SNI as prompted. No owned domain is required. Option 3 reinstalls services, changes existing subscriptions and can stop Nginx.
3. In `vasma`, choose `7 → 7` and select a user. Download the displayed `android.json` via SFTP and import it as a local profile in sing-box for Android. Keep it private. This creates a local file without hosting a subscription. Use a protocol with a sing-box node export such as VLESS REALITY Vision.
4. For existing HTTPS subscriptions, regenerate with `7 → 6` and refresh the client. Option `7 → 2` displays existing links. Local files need a fresh export and import.

In rule mode, private addresses go direct. Telegram and supported calling apps use the selected proxy for public traffic when Android can identify the app. Domain rules and Telegram IP ranges provide additional coverage. Other mainland Chinese destinations go direct. Overseas and unmatched traffic defaults to the selected proxy. STUN is no longer rejected globally. VLESS Vision uses XUDP. Initial startup requires rule-set downloads.

Run `python3 tests/test_sing_box.py -v` with Bash and jq. Set `SING_BOX` or place the core on PATH to check generated profiles.

- [Thanks to JetBrains for providing non-commercial open source software development authorization](https://www.jetbrains.com/?from=v2ray-agent)


[![License: AGPL v3](https://img.shields.io/badge/License-AGPL%20v3-blue.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![Telegram Channel](https://img.shields.io/badge/Telegram-Channel-blue)](https://t.me/v2rayAgentChannel)
[![Telegram Group](https://img.shields.io/badge/Telegram-Group-blue)](https://t.me/technologyshare)
[![Official Website](https://img.shields.io/badge/Website-v2ray--agent.com-blue)](https://www.v2ray-agent.com/)
[![English Version](https://img.shields.io/badge/English-Version-blue)](README_EN.md)

An installation and management script for Xray-core and sing-box, with regular host deployment and standalone Docker Reality deployment.

## Features

*   **Multi-core Support:** Supports Xray-core and sing-box, either separately or in combination.
*   **Multi-protocol Support:** Supports VLESS (TLS, Reality, XHTTP), VMess, Trojan, Hysteria2, Tuic, NaiveProxy, AnyTLS, and standalone SOCKS5 inbound.
*   **TLS and Reality:** TLS protocols can use acme.sh for automatic certificate issuance and renewal; Reality supports deployment without a domain.
*   **Easy Management:** Provides menus for users, configurations, core versions, logs, and certificates, with QR codes and client node output.
*   **Subscription Support:** Generates and manages subscription links, including remote subscription configuration.
*   **Traffic Routing:** Provides WARP/WireGuard (IPv4/IPv6), IPv6, SOCKS5, DNS, VMess+WS, and SNI reverse-proxy routing.
*   **Network Policy Management:** Supports Hysteria2 port hopping, domain blacklists, and BT/P2P download restrictions.
*   **Docker Reality:** Runs VLESS-Reality in Docker without a domain, with Vision, XHTTP, or combined modes and both interactive and CLI operation.
*   **For more content, please visit the [Official Website](https://www.v2ray-agent.com/categories/jiao-cheng), [Backup](https://www.592083.com/categories/jiao-cheng)**

## Requirements

*   **Regular installation:** Linux with root privileges; CentOS, Debian, Ubuntu, and Alpine are supported on amd64/x86_64 and arm64/aarch64.
*   **Docker Reality:** Linux with root or sudo privileges and a running Docker daemon; the script can offer to install Docker interactively.

## Quick Start

### Installation

```
cd "$HOME" && tmp=$(mktemp) && wget -O "$tmp" "https://raw.githubusercontent.com/ovslly/v2ray-agent/fix/android-telegram/shell/install_en.sh" && bash -n "$tmp" && chmod 700 "$tmp" && mv -b "$tmp" install.sh && bash install.sh
```

### Usage

After installation, run the following command to open the management menu again:

```
vasma
```

### Docker Reality

```
wget -P /root -N "https://raw.githubusercontent.com/ovslly/v2ray-agent/fix/android-telegram/shell/docker_reality_en.sh" && chmod 700 /root/docker_reality_en.sh && /root/docker_reality_en.sh
```

The Docker launcher supports Reality Vision, Reality XHTTP, or both modes. After installation, run `vasmad` to reopen its menu. See the [Docker Reality guide](https://www.v2ray-agent.com/archives/019e1b57-92b3-70ab-8919-cdf8c0bb4fe9).

## Documentation and Guides

*   [From Beginner to Master with the 8-in-1 Script](https://www.v2ray-agent.com/archives/1710141233)
*   [Quick Script Setup Tutorial](https://www.v2ray-agent.com/archives/1682491479771)
*   [Script Usage Precautions](https://www.v2ray-agent.com/archives/1679931532764)
*   [Script Exception Handling](https://www.v2ray-agent.com/archives/1684115970026)   
*   [VPS Purchasing Guide](https://www.v2ray-agent.com/archives/1679975663984)
*   [Junk VPS Savior, one-click setup of the latest hysteria2 protocol](https://www.v2ray-agent.com/archives/1697162969693)
*   [RackNerd Low-cost Unicom AS4837 Package, starting from $10/year](https://www.v2ray-agent.com/archives/racknerdtao-can-zheng-li-nian-fu-10mei-yuan)
*   [Recommended High-Quality Bandwagon Host Packages](https://www.v2ray-agent.com/archives/2023nian-ban-wa-gong-ji-fang-tui-jian)
*   [Recommended High-Quality DMIT Packages](https://www.v2ray-agent.com/archives/1679159868033)

## Community & Support

*   **Telegram:** [Channel](https://t.me/v2rayAgentChannel) | [Group](https://t.me/technologyshare)
*   **Website:** [Official](https://www.v2ray-agent.com/) | [Backup](https://www.592083.xyz/)
*   **Feedback:** [Submit an issue](https://github.com/mack-a/v2ray-agent/issues)
*   **X:** [Link](https://x.com/v2rayagent)

## Donation

Thank you for your attention and support for this open source project. If you find this project helpful, you are welcome to donate in the following ways.

*   [Donate by purchasing a VPS](https://www.v2ray-agent.com/categories/vps)
*   [Donate to me via cryptocurrency](https://www.v2ray-agent.com/1679123834836)

## License

This project is licensed under the [AGPL-3.0 License](LICENSE).
