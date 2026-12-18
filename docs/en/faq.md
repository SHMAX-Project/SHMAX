# Frequently asked questions

[Русский](../ru/faq.md) · [All guides](README.md)

## Does everyone need the MAX app?

Group members reply in Telegram. The owner connects one regular MAX account and needs access to its phone number. The official app may be necessary to enable two-factor authentication. A MAX bot cannot replace the account. [Sign-in details](max-without-phone.md).

## Why can a member read a topic but not reply?

Telegram controls access to the history. In SHMAX, choose the group under **Users**, approve the sender and check the role. New users start with `read_only`. Telegram administrators also need approval in SHMAX.

To find members who haven’t posted, use [member synchronization](telegram-group.md#automatic-participant-discovery). It needs an API ID and API Hash from my.telegram.org. Keep the API Hash private. The bot tracks membership changes through `chat_member` and can identify the authors of messages it sees. Sync keeps existing permissions and sender names. The bridge works without it.

## Can I share the host address with other services?

Yes. Choose a free port and check `compose.yaml` and `.env` under `/opt/shmax`. Compose defaults to `127.0.0.1`, but the installer can save a LAN address. [Check the port after a reboot](reboot-startup.md).

## What works without Internet access?

The local dashboard can open once the host has its configured address. Delivery needs both messaging services. Release checks and downloads need GitHub. SHMAX checks for updates automatically. An administrator starts the installation.

## Will my data survive an upgrade?

SHMAX keeps [data](data-persistence.md) in `/var/lib/shmax` outside the container. Keep a [backup](backups.md) on separate storage in case the disk fails.

## What if MAX restricts the account?

Review the account requirements and contact MAX support. SHMAX follows the restrictions on the account.
