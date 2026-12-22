# Update SHMAX

[Русский](../ru/updates.md) · [All guides](README.md)

Make a [full backup](backups.md) and keep it off the server. Allow for a brief pause in messaging. The upgrade won’t resend messages that failed earlier.

The update from v0.2.1 to [v0.2.2](../../release/v0.2.2/RELEASE_NOTES.en.md) replaces the dashboard bundle and keeps the existing database schema. Reload any open SHMAX tabs after upgrading.

## Updating from the command line

```bash
sudo shmax update
```

This downloads the latest stable package and verifies its signature with the embedded key. If you already have the archive, follow the [local file instructions](local-update.md). SHMAX builds the new image before stopping the application, then verifies a cold backup of the database, sessions, permissions and files. If startup fails, it tries to restore the previous image and its matching data.

## Using the dashboard

SHMAX checks for releases every 24 hours. Select **Check for updates** to check sooner. Choose **Update** to install. This option requires an available update and a running `shmax-hostd`. If GitHub is unavailable, the bridge can keep delivering messages. If the dashboard reports a missing source, check `SHMAX_UPDATE_REPO_URL=https://github.com/SHMAX-Project/SHMAX`.

The `stable` channel skips prereleases. The `beta` channel includes them. Versions follow SemVer, so `0.2.0-beta.2` precedes `0.2.0`. SHMAX checks the HTTPS destination at every redirect and sends a GitHub token only to `api.github.com`. Checksums in `release-manifest.json` and `SHA256SUMS` must agree when both files are available.

The host service checks the downloaded archive’s SHA-256, makes a backup and updates files in `/opt/shmax`, keeping `compose.yaml` and `.env`. It then checks readiness through the host address. The release archive leaves `/var/lib/shmax` intact.

## Check the result

Check the application and hostd versions, address, port and [journal](event-journal.md). Test messages in both directions. If startup failed, check the [rollback result](recovery.md). Keep the server address stable with a DHCP reservation or a static address. After a scheduled [reboot](reboot-startup.md), repeat the checks without starting services by hand.

Upgrading from v0.2.0 to [v0.2.1](../../release/v0.2.1/RELEASE_NOTES.en.md) preserves the database schema. If SHMAX couldn’t record a successful update immediately, it restores the journal entry after restart.

## Upgrading to v0.2.0

Migration `0012` preserves chats, topics, messages, mappings, sessions and grants for the previously active group. Disabled groups stay disabled. Set permissions separately for new groups. Going back to the old schema requires a pre-upgrade backup.

SHMAX checks the original destination of queued MAX messages. Pending Telegram replies without a stored sender ID need manual review. A display name alone can’t establish permission to send. New records include the sender ID and delivery status per group.
