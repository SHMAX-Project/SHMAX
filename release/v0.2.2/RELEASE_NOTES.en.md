# SHMAX v0.2.2

This update refreshes the libraries that handle navigation and translations in the dashboard. The installation archive includes a prebuilt dashboard with React Router 7.18.8 and i18next 26.7.2. Message routing and the database schema are unchanged.

Make a full backup and store it off the server before running `sudo shmax update`. After the service restarts, check the version in the dashboard and send a test message in each direction.

For a manual installation, download `shmax-v0.2.2.tar.gz`, `SHA256SUMS`, `SHA256SUMS.sig` and `release-public.pem`. Choose the `-source` archive if you plan to build the dashboard yourself. The release verification key is unchanged.

[Installation and signature verification](../../docs/en/installation.md) · [Update from a file](../../docs/en/local-update.md) · [Русский](RELEASE_NOTES.ru.md)
