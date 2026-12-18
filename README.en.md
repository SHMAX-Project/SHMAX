<picture>
  <source media="(max-width: 700px)" srcset="docs/assets/conversation-mobile.en.svg">
  <img src="docs/assets/conversation.en.svg" width="100%" alt="A customer asks about an order in MAX. Anna replies in a Telegram topic. Her reply appears with her name in the original MAX chat.">
</picture>

<h1 align="center">SHMAX</h1>
<p align="center"><strong>Reply to MAX messages from Telegram topics</strong><br>Connect one MAX account on your own server. Give each team a private Telegram group.</p>

<p align="center">
<a href="https://github.com/SHMAX-Project/SHMAX/releases/tag/v0.2.1"><img src="https://img.shields.io/badge/release-v0.2.1-2563eb" alt="Stable release v0.2.1"></a>
<a href="https://github.com/SHMAX-Project/SHMAX/actions/workflows/ci.yml"><img src="https://github.com/SHMAX-Project/SHMAX/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
<a href="docs/en/installation.md"><img src="https://img.shields.io/badge/Debian_13-amd64-A81D33" alt="Debian 13 · amd64"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0%2B-059669" alt="AGPL-3.0-or-later"></a>
</p>

<p align="center"><a href="#quick-start">Install</a> · <a href="docs/en/use-cases.md">Use cases</a> · <a href="#interface">Screenshots</a> · <a href="docs/en/README.md">Guides</a> · <a href="README.md">Русский</a></p>

A customer asks in MAX whether an order is ready. Anna sees the question in a Telegram topic and replies that they can pick it up by seven. The answer appears in the original MAX chat. With sender labels enabled, the customer can see who replied.

The exchange above is fictional. The screenshots below show the actual dashboard with sample data.

## Is SHMAX for you?

Run SHMAX on your own server. Team members only need Telegram for day-to-day conversations. The owner signs in to a regular MAX account using its phone number and may need the official app to set up two-factor authentication.

| Who needs the messages? | How to set it up | What to check |
| --- | --- | --- |
| Just you | Create a private group with one topic per MAX chat | Approve yourself as a sender even if you own the Telegram group |
| Two departments | Connect separate groups to the same bot. A chat can reach both groups | Check each group’s members and decide who can reply to MAX |
| An administrator on duty | Enable the administrator overview and automatic topic creation for new chats | Personal messages can appear here. Only invite people allowed to see the entire account |

**Telegram group membership determines who can read the conversation.** Revoking permission to send in SHMAX leaves the history visible. When someone changes teams, review both their Telegram membership and their SHMAX permissions. Messages already delivered stay in the original group.

[Separate your teams](docs/en/multi-group.md) · [When you need the MAX app](docs/en/max-without-phone.md)

## Quick start

Use a **Debian 13 amd64** server with systemd, curl, root or sudo access and a connection to both services. Create a [bot](docs/en/telegram-bot.md) and a [private group with topics](docs/en/telegram-group.md). Disable Privacy Mode in BotFather. Let the bot send messages and manage topics in your group.

```bash
curl -fsSL https://raw.githubusercontent.com/SHMAX-Project/SHMAX/main/install.sh | sudo bash
```

The [installer](install.sh) downloads the stable release, verifies its signature and checksums, sets up Docker and Compose, then prints a one-time setup link.

1. Open the link and create a local owner account. If you’re moving an existing installation, choose [Restore from backup](docs/en/restore.md).
2. In the [wizard](docs/en/first-setup.md), sign in to MAX, save your bot token and request a pairing code. Send `/shmax_connect CODE` in the group’s **General** topic, replacing `CODE` with the value from the dashboard.
3. Choose one MAX chat. Under **Users**, select the group and approve one person to reply.

[Installation guide](docs/en/installation.md) · [Verify the archive manually](docs/en/installation.md#manual-archive-installation) · [What changed in v0.2.1](release/v0.2.1/RELEASE_NOTES.en.md) · [Changelog](CHANGELOG.md)

### Your first working conversation

Ask someone to send a short message and a photo in MAX. Find both in the right Telegram topic. Reply to the message and ask the sender to check that it arrived in MAX. If the photo arrived but the reply didn’t, check the [sender’s permissions in that group](docs/en/users-acl.md), then look for the delivery attempt in the [event journal](docs/en/event-journal.md).

## Interface

The dashboard shows the connection to each service, the groups in use and the number of messages waiting to go out. If the queue starts growing, compare the time of the first error with the resource graphs for the past 15 minutes or hour. A restart clears the graphs.

![SHMAX dashboard: connections, working groups, queue and resource graphs](docs/assets/screenshots/dashboard-desktop.png)

<details>
<summary><strong>Explore chat routing, permissions and the mobile interface</strong></summary>

### Which chat goes where

![MAX chats mapped to Telegram topics](docs/assets/screenshots/chat-routing.png)

### Who can reply

![SHMAX participants, roles and permissions](docs/assets/screenshots/users.png)

### Networking and event history

| Independent MAX connection | Investigate delivery issues |
|---|---|
| ![MAX networking settings](docs/assets/screenshots/max-network.png) | ![SHMAX event journal](docs/assets/screenshots/event-journal-desktop.png) |

[One-hour graphs](docs/assets/screenshots/dashboard-hour.png) · [Graphs on mobile](docs/assets/screenshots/mobile-resource-charts.png) · [Mobile event journal](docs/assets/screenshots/event-journal-mobile.png)

<p align="center"><img src="docs/assets/screenshots/mobile-dashboard.png" width="320" alt="SHMAX dashboard on a phone"></p>

[How the screenshots were taken](docs/assets/screenshots/README.md).

</details>

## When a message goes missing

MAX and Telegram can each use a direct connection, HTTP, SOCKS5 or managed Xray. If one service goes offline, check its connection, the queue and the [event journal](docs/en/event-journal.md). A dropped connection can leave the server unsure whether a message arrived. Check the conversation before resending to avoid duplicates.

SHMAX supports documents, selected video formats and albums of 2–10 photos from MAX to Telegram. If the text arrives without the file, check the [attachment limits](docs/en/media.md). SHMAX does not automatically import old MAX history. Your server stores the bridge data. Messages still pass through MAX and Telegram.

[Troubleshooting](docs/en/troubleshooting.md) · [Telegram recovery](docs/en/telegram-recovery.md) · [FAQ](docs/en/faq.md) · [Security](SECURITY.md)

## Updates and persistent data

The database, settings and sessions live in `/var/lib/shmax`, outside the container. Keep a [backup](docs/en/backups.md) and run `sudo shmax update`. SHMAX stops the application and takes another backup before switching versions. If the new version fails to start, it tries to restore the previous image and data. [Check the result](docs/en/updates.md).

To move servers, export an encrypted `.shmax` file. Stop the old instance before [restoring on the new server](docs/en/restore.md). Only one server should use the same bot and MAX account at a time.

Installation and upgrade tests ran on Debian 13 amd64. The ARM64 and ARMv7 Docker builds are experimental. Testing on physical ARM devices is still incomplete.

[First deployment](docs/en/deployment-story.md) · [Roadmap](docs/en/roadmap.md)

<details>
<summary><strong>Architecture and release validation</strong></summary>

```mermaid
flowchart LR
    MAX["MAX account"] <--> CORE["SHMAX on your server"]
    CORE <--> TG["Telegram bot"]
    TG <--> A["Working group: chat topics"]
    TG <--> B["Another team"]
    TG <--> ADMIN["Trusted administrator overview"]
    WEB["Dashboard: network, routing, access"] --> CORE
```

The v0.2.1 checks covered a signed Debian 13 amd64 upgrade, data preservation, forced rollback on an isolated system and recovery of the update journal entry after restart. CI checked the code, build and documentation.

[Release validation](docs/en/testing.md) · [Architecture](docs/en/architecture.md) · [Groups and permissions](docs/en/multi-group.md)

</details>

## Documentation and help

[English docs](docs/en/README.md) · [Документация RU](docs/ru/README.md) · [Report a bug](https://github.com/SHMAX-Project/SHMAX/issues/new/choose) · [Contribute](CONTRIBUTING.md) · [Agent instructions](docs/AI_ASSISTANT_GUIDE.en.md)

Include your version, the direction of delivery and the time of the error. Keep tokens, session files and private messages out of reports.

If SHMAX makes it easier to keep up with messages, I’d appreciate a star on GitHub.

SHMAX is an independent project, unaffiliated with the companies operating MAX or Telegram. [AGPL-3.0-or-later](LICENSE) · [Third-party licenses](THIRD_PARTY_NOTICES.md) · [Name and branding](TRADEMARKS.md).

Maintained by [Viacheslav Fomenko](https://github.com/viacheslav-fomenko). [More self-hosted projects](https://github.com/viacheslav-fomenko#choose-a-project).

