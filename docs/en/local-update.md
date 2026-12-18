# Update SHMAX from a local archive

[Русский](../ru/local-update.md) · [All guides](README.md)

Download the full `shmax-v0.2.1.tar.gz` package and [verify the signature and checksum](installation.md#manual-archive-installation). The internal file list detects changes inside the archive. Check the release signature before trusting the download. Keep a separate [backup](backups.md).

Replace the sample path with the absolute path to the archive.

```bash
sudo shmax update /path/to/shmax-v0.2.1.tar.gz
```

If your old CLI only accepts `update check` and `update apply`, use the verified standalone `shmax` executable from the same release instead. It uses the system Python installation. Run only one of these commands.

```bash
sudo /path/to/shmax update /path/to/shmax-v0.2.1.tar.gz
```

Once the upgrade succeeds, use the regular `sudo shmax update` command. The existing host runtime still handles other commands.

## When messaging pauses

SHMAX checks the package contents, paths, free space and update lock. It builds a separate image while the old one runs. Messaging pauses when SHMAX stops the application to copy data and switch versions.

The cold backup includes the database, secret store, sessions, settings, file owners and permissions. SHMAX verifies the extracted copy, SQLite integrity and foreign keys. It keeps the exact previous image ID for rollback.

## Check the result

SHMAX checks the published `/health/ready` endpoint, container health, database, storage and a readiness report from this startup. If configured, MAX needs an authenticated connection with a working listener and Telegram needs an active polling loop. The check sends no messages. Test a conversation after the update.

The bind address, file owner and permissions on `.env` stay the same. SHMAX updates the image and deployment IDs after the checks pass. The new files stay in `/opt/shmax/releases/<id>`.

If startup fails, look in `/var/backups/shmax/update-<id>` (mode `0700`) for the update stages, container state, exit status and redacted error details. SHMAX rechecks the verified backup’s checksum, restores the data and starts the previous image without rebuilding it. If you see `UPDATE AND ROLLBACK FAILED`, preserve the report and data and follow the [recovery guide](recovery.md).
