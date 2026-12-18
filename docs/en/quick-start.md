# Your first conversation through SHMAX

[Русский](../ru/quick-start.md) · [All guides](README.md)

You need a Debian 13 amd64 server with systemd, curl and root or sudo access, a regular MAX account and a [Telegram bot](telegram-bot.md). The owner needs access to the MAX phone number. If you’re moving servers, [make a backup](backups.md) first.

## On the server

```bash
curl -fsSL https://raw.githubusercontent.com/SHMAX-Project/SHMAX/main/install.sh | sudo bash
```

The installer verifies the signed release, prepares Docker and the directories `/opt/shmax` and `/var/lib/shmax`, starts the container and waits for `/health/ready`. A fresh installation prints a one-time setup link. Keep it private. If you already downloaded the archive, use the [manual installation guide](installation.md#manual-archive-installation).

## In your browser and Telegram

1. Open the link on a device that can reach the dashboard. Create the owner account and start the [wizard](first-setup.md).
2. Sign in to MAX. Connect the bot and a [private group with topics](telegram-group.md). Send `/shmax_connect CODE` in General, replacing `CODE` with the one-time pairing code from the dashboard.
3. Select one MAX chat and approve one group member to reply. Ask someone to write in that MAX chat. Reply in the matching Telegram topic and check that the reply reached the original chat.

## If the dashboard won’t open

```bash
sudo systemctl status shmax-boot.service --no-pager
sudo docker compose -f /opt/shmax/compose.yaml ps
```

Check `SHMAX_BIND_ADDR` and `SHMAX_PORT` in `/opt/shmax/.env`. On the server, request `/health/ready` at that address and port. Use `127.0.0.1` for a bind address of `0.0.0.0`. For a LAN binding, use that specific address. Keep the environment file private.

[Missing replies](troubleshooting.md) · [Container recovery](recovery.md)
