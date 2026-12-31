# `gcloud pubsub snapshots`

Manage Cloud Pub/Sub snapshots. Back to [index](index.md).

### `create`  ⚠️ write

Creates one or more Cloud Pub/Sub snapshots.

```bash
gcloud pubsub snapshots create SNAPSHOT … --subscription
```

- `--subscription`: The subscription whose backlog the snapshot retains. Specifically, the created…

Flags: `--labels`, `--subscription-project`, `--tags`

### `delete`  ⚠️ write

Deletes one or more Cloud Pub/Sub snapshots.

```bash
gcloud pubsub snapshots delete SNAPSHOT …
```

### `describe`

Describes a Cloud Pub/Sub snapshot.

```bash
gcloud pubsub snapshots describe SNAPSHOT
```

### `list`

Lists all the snapshots in a given project.

```bash
gcloud pubsub snapshots list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
