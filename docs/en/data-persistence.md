# Where SHMAX stores your data

[Русский](../ru/data-persistence.md) · [All guides](README.md)

Keep `/var/lib/shmax` mounted when you replace the container. It holds the database, settings and MAX session. Losing `secrets/` makes stored secrets unreadable. Losing `sessions/` means signing in to MAX again.

| Path | Contents |
| --- | --- |
| `/opt/shmax` | Application files, `install.sh`, `boot/shmax-boot.sh`, `compose.yaml` and `.env`. Updates preserve the last two files |
| `/var/lib/shmax/db/shmax.db` | SQLite database with Alembic migrations |
| `/var/lib/shmax/secrets/` | AES-256-GCM SecretStore and its master key with mode `0600` |
| `/var/lib/shmax/sessions/max/` | PyMax session |
| `/var/lib/shmax/sessions/telegram/` | Compatibility directory. The Bot API has no session file. Member sync keeps its session in memory |
| `/var/lib/shmax/state/` | Watchdog state, Telegram connection choice, setup state and event journal |
| `/var/lib/shmax/backups/` | Local archives with mode `0600` |
| `/var/lib/shmax/cache/` | Temporary files |
| `/run/shmax/hostd.sock` | Host service socket with mode `0660` for the `shmax` group |

Backups include the database snapshot, state, sessions, cached Xray node and SecretStore **with its master key**. They exclude the general cache, logs, temporary files and backups themselves. Links outside the data directory are rejected. Local archives can be unencrypted. Use a [password-encrypted export](backups.md) to move servers.
