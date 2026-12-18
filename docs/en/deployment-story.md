# First deployment experience

[Русский](../ru/deployment-story.md) · [All guides](README.md)

The first deployment of SHMAX v0.1.0 ran on the project owner’s existing server. After the update,
readiness checks reported the database, storage and runtime available.
The owner confirmed that the updated installation was working.

That deployment led to the [one-line installer](installation.md). The manual archive option remains available. Public release acceptance separately covered clean
Debian 13 amd64, updates preserving synthetic data, and rollback after a forced
candidate failure.

[VM acceptance results](https://github.com/SHMAX-Project/SHMAX/actions/runs/38054225801).

This deployment confirmation is not a performance benchmark. Message-volume
statistics, extended load testing and real-world reports covering every attachment
type have not been published yet.
