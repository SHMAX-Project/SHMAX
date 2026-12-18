# Security model

[Русский](../ru/security.md) · [All guides](README.md)

The web container has no Docker socket. It sends a limited set of requests to `shmax-hostd`. The host service validates the arguments and accepts no shell commands. SHMAX checks permissions and topic mappings before forwarding messages. An explicit proxy setting stays in effect if the connection fails.

SecretStore encrypts tokens, API hashes and proxy passwords with AES-256-GCM. The API masks saved values. MAX keeps its session in a separate file with mode `0600`. The database contains user IDs and delivery records. Keep session files, database copies, keys and unredacted logs private.

SHMAX uses Argon2id for administrator passwords, signed sessions with revocation, CSRF protection, rate limits and security headers. Backup files use mode `0600`. Update checks cover the source and SHA-256. Xray listens on loopback. See the [Russian table of stored secrets](../ru/security.md).

A normal local `.shmax` includes the master key and is not encrypted as a whole.
Protect it as a secret or create `.shmax.enc` via CLI/API. See [backups](backups.md).

## Member synchronization

Optional MTProto **bot** sync discovers silent members; `chat_member` updates membership. New users stay unapproved (`read_only`); Telegram admin grants no SHMAX admin. API Hash is encrypted in SecretStore; the session exists only in memory. The bridge works without sync configuration. See [Telegram group](telegram-group.md#automatic-participant-discovery) for network, backup and Privacy Mode limitations.

### Changing the sender name

The existing nickname PATCH requires an authenticated administrative session and CSRF. Server validation trims whitespace, limits values to 64 Unicode characters and rejects newlines, controls and invisible formatting controls while preserving emoji joiners. Empty values clear the override. Mutation leaves ACL, membership and Telegram-admin state unchanged; synchronization never overwrites the signature.

## Portable backups

Portable v2 encrypts the entire file and manifest with Argon2id/AES-GCM.
Export requires admin/owner; import/restore requires owner, CSRF and rate limits.
Hostd accepts only fixed operations and a job ID; web never receives Docker access.
A shared host lock prevents conflicting mutations; a durable journal precedes
pause/stop/swap and supports startup recovery. Hostd has CAP_CHOWN,
CAP_DAC_OVERRIDE and CAP_FOWNER for data access/ownership; web has no capabilities.
The retained previous/ safety copy is unencrypted and sensitive.
See [limits/format](backups.md) and [owner policy](restore.md).
