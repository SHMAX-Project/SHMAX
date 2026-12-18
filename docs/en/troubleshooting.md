# Troubleshooting SHMAX

[Русский](../ru/troubleshooting.md) · [All guides](README.md)

Find the first missing message in the [event journal](event-journal.md) by time and direction. If a service never acknowledged delivery, check the destination chat before trying again. The message may have arrived just before the connection dropped.

## The dashboard won’t open

Check the services, published port and startup logs on the host.

```bash
sudo systemctl status shmax-boot.service shmax-hostd.service --no-pager
sudo journalctl -u shmax-boot.service -n 50 --no-pager
sudo docker compose -f /opt/shmax/compose.yaml ps
sudo docker port shmax-web-1
sudo ss -ltnp | grep 8787
```

Replace 8787 with your port if you changed it. Compare the address and port with `/opt/shmax/.env`. A reboot may have changed the host address. Restore it or fix the binding. Keep the dashboard on the intended interface. If the container runs but the port is missing, see [startup checks](reboot-startup.md).

## MAX or Telegram is offline

| Symptom | What to check |
| --- | --- |
| MAX shows `RECONNECTING` or `VERIFICATION_UNAVAILABLE` | Check the [network](max-network.md) and wait for the next retry. Keep the session file |
| MAX shows `AUTH_REQUIRED` | [Sign in again](max.md). If MAX requires you to set a two-factor password, use the official app |
| Bot verification fails | Test the [Telegram connection](telegram-network.md) before checking the token in BotFather. Check the [retry timer](telegram-recovery.md) |
| Xray can’t reach Telegram | Check the selected node, subscription validity and `/api/telegram/xray/status`. A running local proxy may still be unable to reach Telegram |
| The bot ignores `/shmax_connect` | Check Topics, bot permissions and `/setprivacy` in BotFather. Request a fresh code and send it in General in the right [group](telegram-group.md). A successful `getMe` only checks the bot’s identity and API access |

## Messages and attachments

- **A reply reached the wrong chat.** Disable the incorrect [mapping](chats-routing.md). Check the group, topic ID and MAX chat, then test with a harmless message.
- **A new member can’t reply.** Check [approval and role](users-acl.md) in the correct group. Optional MTProto synchronization discovers members and leaves new users with the `read_only` role.
- **Duplicate messages.** Make sure only one instance is running after a move. Compare delivery attempts in the journal and look for `echo` or `duplicate` in the [technical logs](logs.md).
- **Text arrived instead of a file.** Check [file type and size](media.md). Animated stickers use a preview frame when available or a text description.
- **A captionless album went missing.** In v0.1.1 and v0.1.2 an album without a caption or sender name could trigger an `AttributeError` before entering the queue. The fix shipped in v0.1.3. Old messages won’t retry automatically. Look for `message.processing_failed` for new failures.

## Backups, updates and migration

If a backup fails, run `df -h /var/lib/shmax` and check directory permissions. If release checks fail, verify `SHMAX_UPDATE_REPO_URL` and GitHub access. Message forwarding can continue while GitHub is unavailable.

After a failed [update](updates.md), check the rollback result. If migration reports `rollback_failed`, keep the original data, the `previous/` directory and the journal. Keep the database intact if an Alembic migration fails. [Restore](restore.md) · [What to include in a support request](../../SUPPORT.md)
