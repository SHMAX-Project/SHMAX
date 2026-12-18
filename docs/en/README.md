# SHMAX guide

[Русский](../ru/README.md) · [Project overview](../../README.en.md) · [What changed in v0.2.1](../../release/v0.2.1/RELEASE_NOTES.en.md)

Start with one MAX chat, one private Telegram group and one person allowed to reply. [Test a conversation](quick-start.md) before adding the rest of the team.

## Connect an account and a group

| Task | Guides |
| --- | --- |
| Decide whether SHMAX fits | [How it works](overview.md) · [Examples](use-cases.md) · [When you need the MAX app](max-without-phone.md) |
| Install on a server | [Debian 13 amd64](installation.md) · [Experimental ARMv7 build](odroid-xu4-armv7.md) |
| Complete setup | [First login](first-setup.md) · [MAX connection](max-network.md) · [MAX codes and passwords](max.md) |
| Connect Telegram | [Network](telegram-network.md) · [Xray](xray.md) · [Bot](telegram-bot.md) · [Group and topics](telegram-group.md) |
| Route conversations | [Chat mappings](chats-routing.md) · [Send permissions and names](users-acl.md) · [Teams and administrator overview](multi-group.md) |

## Find out what went wrong

| Symptom | Where to look |
| --- | --- |
| The text arrived without the photo | [Attachments, albums and limits](media.md) |
| A reply went missing | [Queue and graphs](dashboard.md) · [Event journal](event-journal.md) · [Technical logs](logs.md) |
| The bot lost its connection | [Telegram recovery](telegram-recovery.md) · [Diagnostics](diagnostics.md) |
| The dashboard won’t open after a reboot | [Startup](reboot-startup.md) · [Recovery](recovery.md) |
| Something else went wrong | [Troubleshooting](troubleshooting.md) · [FAQ](faq.md) |

## Maintain the server

- [Data locations](data-persistence.md) · [Security](security.md) · [Backups](backups.md) · [Migration and restore](restore.md)
- [Dashboard and CLI updates](updates.md) · [Update from a file](local-update.md) · [Automation guide](../AI_ASSISTANT_GUIDE.en.md)

## Development

[Architecture](architecture.md) · [Local build](development.md) · [Tests](testing.md) · [Release process](release-process.md) · [First deployment](deployment-story.md) · [Roadmap](roadmap.md)
