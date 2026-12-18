# Recover a SHMAX installation

[Русский](../ru/recovery.md) · [All guides](README.md)

Preserve `/var/lib/shmax`, `/opt/shmax/.env` and `/opt/shmax/compose.yaml` before starting repairs. Check that you have a copy on separate storage. Start with the [service and port checks](troubleshooting.md).

## After an update fails

Check which version started and how rollback ended. If the previous version is running, sign in and test a conversation in both directions. If that version also failed to start, keep the [update report](local-update.md) and data. Follow the recovery instructions in the report before trying again.

## The application is damaged but the data is intact

Use the extracted, [verified archive](installation.md#manual-archive-installation) for your version. From the archive root, review the plan first.

```bash
sudo bash deploy/installer/install.sh --mode repair --dry-run
```

Check the host and directories before repeating the command without `--dry-run`. Repair rebuilds the application layout and services. To recover earlier settings, [restore a backup](restore.md).

The `--mode uninstall` option leaves your data on disk. The `--purge` flag permanently deletes it. Leave it out of recovery procedures.
