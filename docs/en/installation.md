# Install SHMAX

[Русский](../ru/installation.md) · [All guides](README.md)

Use Debian 13 amd64 with systemd, curl and root or sudo access.
Both installation methods use the same application and persistent `/var/lib/shmax` data.
Network access to GitHub, Debian/Docker repositories and build dependencies is required.

## One-line installation

```bash
curl -fsSL https://raw.githubusercontent.com/SHMAX-Project/SHMAX/main/install.sh | sudo bash
```

The bootstrap downloads the latest published stable release from the official
repository, verifies its RSA-3072/SHA-256 signature using the embedded public key,
checks archive and file integrity, then runs the full installer. Missing Docker
Engine, Compose v2 and dependencies are installed from official APT repositories.
The installer does not reconfigure SSH or disable the firewall.

Stable release [v0.2.2](https://github.com/SHMAX-Project/SHMAX/releases/tag/v0.2.2) is available.
Drafts and prereleases are rejected.

After successful health checks, open the printed web address and setup link in your
browser. Re-running on an existing installation offers a safe update and preserves
settings, keys and sessions. Confirm the update in your terminal. If a previous installation stopped halfway, follow the [recovery guide](recovery.md).

## Manual archive installation

To inspect the files first, download four files into an empty directory from [release v0.2.2](https://github.com/SHMAX-Project/SHMAX/releases/tag/v0.2.2). You need the full `shmax-v0.2.2.tar.gz` package, `SHA256SUMS`, `SHA256SUMS.sig` and `release-public.pem`. The source archive omits the built `frontend/dist`. Even a manual installation needs network access to build the container.

Check the key file’s SHA-256 against a trusted copy. The expected value for this release is `35cd7ddcf79cc3d66a1698e9be32d5d042815b9dacae08b6a088a9c03adbd4ac`. [Repository key](../../deploy/bootstrap/release-public.pem).

```bash
sha256sum release-public.pem
```

If the digest matches, verify the signature and the entry for this exact archive.

```bash
openssl dgst -sha256 -verify release-public.pem -signature SHA256SUMS.sig SHA256SUMS &&
  grep -F '  shmax-v0.2.2.tar.gz' SHA256SUMS | sha256sum -c -
```

Continue only after both `Verified OK` and `shmax-v0.2.2.tar.gz: OK`. Stop on any error.

```bash
tar -xzf shmax-v0.2.2.tar.gz && cd shmax-v0.2.2
```

Review `deploy/installer/install.sh` and run it from the `shmax-v0.2.2` directory.

```bash
sudo bash deploy/installer/install.sh --mode install
```

## Updates

To install the latest signed stable release, run this on the server.

```bash
sudo shmax update
```

SHMAX builds the image before downtime, takes and verifies a cold backup, then starts the new version. If the checks fail, it tries to restore the previous image and data. Look for the report under `/var/backups/shmax`.

[Update from a local archive](local-update.md) · [Check the result](updates.md)

## Full installer modes

Run from the complete extracted archive; add `--dry-run` to preview.

| Mode | Behavior |
|---|---|
| `--mode install` | Initial application, Docker and service installation |
| `--mode repair` | Repair deployment while retaining data |
| `--mode upgrade` | Refresh deployment while retaining data; back up first |
| `--mode uninstall` | Remove application, retain data |

For routine updates, `sudo shmax update` also backs up data, checks startup and attempts rollback if needed. `--purge` deletes user data and requires separate confirmation.

## Paths and services

- `/opt/shmax`: deployment, compose and boot files.
- `/var/lib/shmax`: persistent database, settings, secrets, sessions and backups.
- `/opt/shmax-hostd`: separate root-owned Python runtime and CLI.
- `shmax-hostd.service` and `shmax-boot.service`: verified before startup.

The application runs without root and connects to a restricted hostd socket;
its container does not receive the Docker socket.

[First setup](first-setup.md) · [Backups](backups.md) ·
[Restore](restore.md) · [Web interface updates](updates.md).
