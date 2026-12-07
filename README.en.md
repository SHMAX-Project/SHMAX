<p align="center"><img src="frontend/public/shmax-icon-256.png" width="96" height="96" alt="SHMAX mascot"></p>

<h1 align="center">SHMAX</h1>
<p align="center"><strong>MAX on your server. Telegram on your phone.</strong></p>
<p align="center">Prefer not to install MAX on your personal phone?<br>SHMAX connects your account on a server or VPS.<br>Receive messages and reply from Telegram topics.</p>
<p align="center"><a href="#quick-start">Install</a> · <a href="docs/en/use-cases.md">Choose a workflow</a> · <a href="#interface">See the interface</a> · <a href="README.md">Русский</a></p>

<p align="center">
<a href="https://github.com/SHMAX-Project/SHMAX/releases/tag/v0.2.1"><img src="https://img.shields.io/badge/release-v0.2.1-2563eb" alt="Stable release v0.2.1"></a>
<a href="https://github.com/SHMAX-Project/SHMAX/actions/workflows/ci.yml"><img src="https://github.com/SHMAX-Project/SHMAX/actions/workflows/ci.yml/badge.svg?branch=main" alt="CI"></a>
<a href="docs/en/installation.md"><img src="https://img.shields.io/badge/Debian_13-amd64-A81D33" alt="Debian 13 · amd64"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-AGPL--3.0%2B-059669" alt="AGPL-3.0-or-later"></a>
</p>

![How it works: a message in MAX → a Telegram topic → a reply in MAX](docs/assets/message-flow.en.svg)

*The diagram uses fictional messages. Screenshots below show the actual interface with demonstration data.*

## Is SHMAX for you?

**People message you in MAX; you want to reply from Telegram.** SHMAX is a self-hosted bridge for an existing MAX account. Each selected conversation gets a Telegram topic; your contacts keep using MAX.

| Your workflow | Set up |
|---|---|
| Personal chats | One private Telegram group with a topic per MAX chat |
| Several teams | Separate private groups and per-group permissions to reply |
| Administrator overview | A trusted group for new chats, incoming messages and confirmed replies |

**Before you start:** one Debian 13 amd64 server, root/sudo access, one MAX account, a Telegram bot and a private group with topics. The MAX account owner must complete sign-in and any provider checks; an official client may be needed for 2FA setup. Daily messaging can then stay in Telegram.

[Workflows step by step](docs/en/use-cases.md) · [Initial sign-in and privacy](docs/en/max-without-phone.md)

## Quick start

You need a **Debian 13 amd64 server**, root/sudo access, one regular MAX account and your own Telegram bot. Create a private Telegram group with **topics** enabled. Give the bot message-sending and topic-management permissions and disable Privacy Mode.

```bash
curl -fsSL https://raw.githubusercontent.com/SHMAX-Project/SHMAX/main/install.sh | sudo bash
```

The installer downloads the latest stable release, verifies the package signature and integrity, prepares Docker/Compose and prints the setup link.

**Latest stable release — [SHMAX v0.2.1](https://github.com/SHMAX-Project/SHMAX/releases/latest).** [Release notes](release/v0.2.1/RELEASE_NOTES.en.md) · [Changelog](CHANGELOG.md).

1. **Open the link and create the SHMAX owner.** This is a local dashboard account.
2. **Connect MAX and Telegram in the wizard.** Their network settings are independent. The wizard guides you through MAX sign-in, the bot and group pairing.
3. **Select MAX chats and approve senders.** Each chat gets a topic. Send a message from MAX and reply from Telegram to check both directions.

[Installation guide](docs/en/installation.md) · [Step-by-step wizard](docs/en/first-setup.md) · [Manual installation with signature verification](docs/en/installation.md#manual-archive-installation) · [Troubleshooting](docs/en/troubleshooting.md)

### Your first working conversation

Start with **one chat and one approved sender**. Send a test message in MAX, find its Telegram topic, reply in that topic and check the reply in MAX. A connected dashboard alone is not delivery verification. If a direction fails, check the [event journal](docs/en/event-journal.md) before adding more chats.

## Interface

The dashboard shows MAX and Telegram connectivity, groups, the queue and server resources. Resource charts share a 15-minute or one-hour time axis.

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

Screenshots use demonstration connections, not customer conversations. [Screenshot provenance](docs/assets/screenshots/README.md).

</details>

## What the current version does

| You want to… | SHMAX provides… |
|---|---|
| Reply to MAX from Telegram | Bidirectional messages, reply mapping and sender labels |
| Keep conversations separate | MAX chats mapped to individual topics; a chat can reach multiple groups |
| Work as a team | Per-group send permissions, roles and global user blocking |
| Share attachments | MAX → Telegram photo albums of 2–10 images, documents and supported video; [limits](docs/en/media.md) |
| Configure different connections | Independent direct, HTTP, SOCKS5 and managed Xray networking for MAX and Telegram |
| Investigate an outage | Connection status, queue, event journal and resource graphs |
| Update or move servers | Signed updates, backups and encrypted migration; [update and rollback procedure](docs/en/updates.md) |

## Know before you deploy

- **One MAX account per instance.** Multiple Telegram groups are supported; multiple MAX accounts are not yet supported.
- **Privacy spans the whole delivery chain.** SHMAX stores its data on your server, but messages also pass through MAX and Telegram. Group members can read history according to Telegram rules. Use separate private groups to separate visibility; SHMAX permissions control sending to MAX.
- **Keep administrator overview private.** It may include personal chats from the connected account. Existing MAX history is not automatically imported.
- **The server needs access to both services.** Check status and the journal during an outage. An uncertain external API response cannot guarantee exactly-once delivery.
- **Validated platform: Debian 13 amd64.** ARM64 and ARMv7 are experimental Docker build targets without completed physical acceptance. Resource history is kept in memory for up to one hour.

[FAQ](docs/en/faq.md) · [Security](SECURITY.md) · [Roadmap](docs/en/roadmap.md)

## Updates and persistent data

Configuration, the database and sessions live in `/var/lib/shmax`, outside the container. Run `sudo shmax update`: SHMAX verifies the package, creates a cold backup, checks the candidate and rolls back on failure. Keep a verified backup before upgrading; reverting an older schema requires a pre-upgrade backup.

Use a password-encrypted `.shmax` export to migrate. Stop the original instance before starting the new one: two gateways must not serve the same account and bot simultaneously.

[Backups](docs/en/backups.md) · [Migration and restore](docs/en/restore.md) · [First deployment experience](docs/en/deployment-story.md)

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

If SHMAX is useful to you, star the project or share your workflow in [project issues](https://github.com/SHMAX-Project/SHMAX/issues). Keep credentials, sessions and customer conversations out of public reports.

SHMAX is an independent project, unaffiliated with the companies operating MAX or Telegram. [AGPL-3.0-or-later](LICENSE) · [Third-party licenses](THIRD_PARTY_NOTICES.md) · [Name and branding](TRADEMARKS.md).

Maintained by [Viacheslav Fomenko](https://github.com/viacheslav-fomenko). [More self-hosted projects](https://github.com/viacheslav-fomenko#choose-a-project).

