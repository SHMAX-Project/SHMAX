# How SHMAX works

[Русский](../ru/overview.md) · [All guides](README.md)

A message arrives in MAX. SHMAX looks up the Telegram group and topic for that chat. When an approved team member replies in the topic, SHMAX sends the answer to the original MAX chat. You can include the sender’s name with each reply.

<picture>
  <source media="(max-width: 700px)" srcset="../assets/conversation-mobile.en.svg">
  <img src="../assets/conversation.en.svg" width="100%" alt="Example conversation">
</picture>

## What to connect

Each SHMAX instance uses one regular MAX account. MAX bots cannot sign in here. Your Telegram bot can serve several [private groups](multi-group.md). One MAX chat can reach several groups. Each destination has its own delivery records and message mappings, including those for [albums](media.md).

For personal use, keep the Telegram group private. For a team, choose the work chats and [approve senders](users-acl.md) in each group separately. The automatic administrator overview can include personal chats.

## What stays on the server

SHMAX runs in Docker on Debian 13 amd64. Replacing the container leaves the database, sessions, settings and logs on disk under `/var/lib/shmax`. Keep a [backup](backups.md) off the server.

Configure [MAX](max-network.md) and [Telegram](telegram-network.md) separately. Each can connect directly or use HTTP, SOCKS5 or Xray. The local Xray SOCKS port stays inside the container. Messages pass through both services. SHMAX runs without a developer-hosted relay and sends no [telemetry](../../PRIVACY.md).

[First conversation](quick-start.md) · [Updates and rollback](updates.md)
