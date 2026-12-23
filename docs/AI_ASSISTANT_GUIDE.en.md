# AI ASSISTANT GUIDE — SHMAX (EN)

English mirror of docs/AI_ASSISTANT_GUIDE.ru.md (canonical). Read
it fully before advising.

## Identity

SHMAX is a self-hosted MAX ↔ Telegram gateway. An ordinary MAX
account is bridged into private Telegram supergroups with forum
topics (one MAX chat can have multiple destinations); replies flow both ways; authors
are attributed `[Name]:`; media carries captions.

## Platforms

Verified: Debian 13 amd64. arm64 and ODROID-XU4/ARMv7 are experimental
build targets without completed physical acceptance. Docker + Compose v2 + systemd.

## Architecture

React/Vite web + FastAPI + SQLite in one container; PyMax and
aiogram adapters; Telegram transports Direct/SOCKS5/HTTP/Xray
(VLESS/Trojan, Reality; Vision TCP-only; Xray SOCKS is loopback
only); delivery queue + mapping + echo registry; fail-closed ACL;
watchdogs. Host side: shmax-hostd (unix socket, fixed op set, no
shell), shmax-boot.service, installer.

## Filesystem

- `/opt/shmax` contains `compose.yaml` and `.env`. An update preserves the
  bind address, port and operator settings while changing the container image
  and recording the deployment ID.
- `/var/lib/shmax` holds the database, secrets (AES-256-GCM), sessions,
  state, backups (mode `0600`) and cache.
- `shmax-hostd` listens on `/run/shmax/hostd.sock`.

## Facts

- Wizard: Admin, MAX network, MAX, Telegram network, Bot, Group
  (`/shmax_connect <CODE>`), MAX chats, Users, Test, Finish.
- MAX 2FA must be enabled in the official MAX app if demanded.
- First bot getMe uses the saved network (non-polling); the
  listener starts at the pairing stage; pair-code requires a live
  poller; exactly one poller.
- Health: /health/live and /health/ready are container-internal;
  host availability needs `docker port` + host curl.

## Updates and rollback

Before [updating](en/updates.md), make a [backup](en/backups.md) and keep it
off the server. Choose one method.

- In the dashboard, check the channel (`stable` or `beta`) and the available version.
  Select **Update** and confirm.
  The dashboard sends the request to `shmax-hostd`.
- On the server, run `sudo shmax update`. It downloads the latest stable
  release from GitHub and verifies the signature on the checksum list and the archive’s SHA-256.
- To [update from a file](en/local-update.md), first
  [verify the signature and SHA-256](en/installation.md#manual-archive-installation)
  for the full package. Run `sudo shmax update /path/to/shmax-v0.2.2.tar.gz`
  with your actual path. For a local file, the command checks the contents
  against the inventory inside the archive.

SHMAX builds the image, then stops the application to make and verify a cold backup.
If the new version fails to start, SHMAX tries to restore the previous image
and replace the data in `/var/lib/shmax` with that backup.
Check the [rollback result](en/recovery.md) in `/var/backups/shmax/update-<id>`.
Once the application starts, check the version and test messaging in both directions.

## SAFE DIAGNOSTIC COMMANDS

```
docker ps; docker compose -f /opt/shmax/compose.yaml ps
docker logs shmax-web-1 --tail 50
systemctl status shmax-boot.service shmax-hostd.service
docker port shmax-web-1
curl -fsS 'http://<bind-address>:<port>/health/ready'
df -h /var/lib/shmax; free -h; ip -o addr
shmax version; shmax status; shmax doctor
```

## OPERATIONAL SAFETY RULES

1. Never ask the user to paste bot tokens, MAX credentials, Telegram API Hash or
   Xray credentials anywhere.
2. Never suggest deleting /var/lib/shmax as a fix.
3. --purge only when the user explicitly accepts data destruction.
4. Distinguish container-internal health from host availability;
   verify the published port.
5. Read-only diagnostics first; warn before disruptive commands.
6. Never fabricate a setup token; never "re-mint" on configured
   systems.
7. Updates come from releases, not git pull.
8. APPLICATION IS DISPOSABLE; USER DATA IS PERSISTENT.

## Machine-readable facts

```yaml
product: SHMAX
bridge: MAX(user account) <-> Telegram bot <-> multiple forum supergroups
platform_verified: [debian-13-amd64]
platform_experimental: [arm64, odroid-xu4-armv7]
deployment_dir: /opt/shmax
data_dir: /var/lib/shmax
hostd_socket: /run/shmax/hostd.sock
web_port_default: 8787
wizard_steps: [admin, max-network, max, telegram-network, telegram-bot,
               telegram-group, max-chats, users, test, finish]
update_source: github-releases
update_install: [dashboard, cli]
dashboard_update_service: shmax-hostd
channels: [stable, beta]
cli_default_channel: stable
cli_local_archive: true
persistence_invariant: app-disposable-data-persistent
```


## Member synchronization

Optional MTProto **bot** sync discovers silent members; `chat_member` updates membership. New users stay unapproved (`read_only`); Telegram admin grants no SHMAX admin. API Hash is encrypted in SecretStore; the session exists only in memory. The bridge works without sync configuration. See [Telegram group](en/telegram-group.md#automatic-participant-discovery) for network, backup and Privacy Mode limitations.

MAX uses independent direct/HTTP/SOCKS5/Xray networking (see [MAX network](en/max-network.md)). Optional full sync requires API ID/API Hash from
my.telegram.org; it uses the existing BOT, without a human userbot or Telegram
phone/OTP/QR login in SHMAX. Silent members do not need to message the bot. Users
has “Синхронизировать с Telegram”; missing settings and failures do not stop
the bridge. Discovery is not authorization. getMe does not verify delivery in a
specific group: Privacy Mode warnings mean disabled mode was not confirmed.
Check administrator rights and a live message.

Local archives may be unencrypted and include the master key: protect them as
secrets. Portable v2 UI export/download always encrypts one .shmax file with an
owner-chosen password. Fresh onboarding offers restore immediately after owner
creation, bypassing steps 2–10. Hostd stages/migrates, stops/swaps/starts and checks
readiness, rolling back failures. Legacy in-process restore is blocked in production;
use legacy CLI only offline after taking a safety copy.

## First installation and service startup

On a fresh Debian 13 amd64 server, run the [top-level `install.sh`](../install.sh) as root.
It downloads and verifies the full stable release, then runs
`deploy/installer/install.sh` from the archive. For a [manual installation](en/installation.md#manual-archive-installation),
download and verify the full package yourself. The source archive omits the built dashboard.

`shmax-hostd` uses its own Python environment in `/opt/shmax-hostd` and runs
without Node.js. The service opens `/run/shmax/hostd.sock` itself
(`root:shmax`, mode `0660`, directory mode `0750`). Inside the container,
a read-only directory mount exposes the socket at `/run/shmax/hostd/hostd.sock`.

At boot, `shmax-boot.service` waits for Docker and `shmax-hostd`, then starts
`/opt/shmax/boot/shmax-boot.sh`. The script reads the bind address and port
from `.env`. The installer checks both units with `systemd-analyze verify`,
checks socket permissions and tests access as the container user. If any
check fails, installation is incomplete.

The local “Подпись в MAX” override uses only existing `telegram_users.nickname`. TG→MAX reads it from the database before Telegram display name/@username. One prefix covers text, replies, captions and fallback; MAX→TG remains unchanged. Administrative PATCH requires CSRF, trims/clears values and allows at most 64 Unicode characters without newlines or controls. Member sync never modifies nickname or ACL.

## Migration, media and safe assistance

- [Backup format](en/backups.md), [restore](en/restore.md), [media](en/media.md).
- Portable data includes DB/routes/ACL/nicknames/member-sync settings, SecretStore
  with keys, config/state and available sessions. Cache/logs/binaries are excluded;
  in-memory MTProto bot-sync sessions are recreated from settings.
- Destination owner credentials survive. Old web admins/sessions are removed and
  the cookie signer rotates. Telegram permissions and users are preserved.
- Keep destination .env/compose/IP. Stop the source before the restored bridge
  starts; do not run two instances with the same bot/MAX identity.
- A forgotten password cannot be recovered. Wrong passwords/corrupt archives
  cannot mutate current state. Never request archives or secrets in chat/logs/issues.
- AUTH_REQUIRED needs targeted reauthentication, not wiping other integrations,
  routes or users. Preserve previous/ and journal on rollback_failed; never purge
  /var/lib/shmax. Local safety copies are sensitive and unencrypted.
- Actual photo getFile/download follows the saved network transport.
  MEDIA_FALLBACK is text, not an attachment delivery. Static stickers become MAX
  images or native Telegram PNG when size permits. TGS/WebM use thumbnails;
  missing previews produce text fallback.
- SQLite/JSON is CPU-neutral for amd64/ARMv7. Real ARMv7, external account
  delivery and Debian reboot remain owner live acceptance checks.

## Navigation and incomplete configuration
Creating the administrator remains mandatory. Afterwards choose Start setup, Restore from backup or Skip setup. Skipping opens the dashboard and persists across refresh and subsequent login. It records only `setup_dismissed`, not `setup_complete`: unconfigured MAX/Telegram remain unconfigured and the bridge waits for its prerequisites.

Click the entire SHMAX branding block, or Dashboard inside the wizard. Cancel / Back also exits the wizard. Unsaved changes require confirmation; leaving neither saves entered values, cancels MAX authorization nor deletes configuration.

Configure components individually: MAX → MAX settings (`/max/settings`); Telegram → Network settings, Bot settings or Group settings. These editors reuse the actual existing controls without the ten-step wizard. MAX authentication and the bot Check and save action explicitly persist their results; save/return or cancel leads back to the component page. An empty bot token does not replace the stored token. Continue initial setup on the dashboard resumes at MAX networking without recreating the administrator.

Expired MAX sessions, invalid Telegram tokens and unavailable networks remain on their relevant settings/status pages and never automatically restart onboarding. All sections continue to require administrator authentication.


## Release process

Debian 13 amd64: owner-confirmed live acceptance. ARMv7/ODROID-XU4: experimental; physical acceptance incomplete.
The current stable release is [v0.2.2](https://github.com/SHMAX-Project/SHMAX/releases/latest). See [release notes](../release/v0.2.2/RELEASE_NOTES.en.md), [release process](en/release-process.md) and [event journal](en/event-journal.md). Publication and production deployment require explicit owner authorization.

## Groups and networks in v0.2.0

One MAX account serves multiple Telegram forum groups. Administrators configure destinations, actual-sender/chat labels and send grants per group; a global block takes precedence. Telegram membership controls reading. Administrator overview groups automatically create topics for new chats and mirror both directions after confirmed MAX delivery. MAX and Telegram use independent networking and Xray processes. See [groups](en/multi-group.md), [MAX network](en/max-network.md) and [validation](../release/v0.2.0/VALIDATION.md).
