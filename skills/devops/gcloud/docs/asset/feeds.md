# `gcloud asset feeds`

Manage Cloud Asset Inventory feeds. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud Asset Inventory Feed.

```bash
gcloud asset feeds create FEED_ID (--folder \| --organization \| --project) --pubsub-topic
gcloud asset feeds create feed1 --project=p1
```

- `--folder`: Folder of the feed.
- `--organization`: Organization of the feed.
- `--pubsub-topic`: Name of the Cloud Pub/Sub topic to publish to, of the form…
- `--project`: project of the feed. The Google Cloud project ID to use for this invocation.…

Flags: `--asset-names`, `--asset-types`, `--condition-description`, `--condition-expression`, `--condition-title`, `--content-type`, `--relationship-types`

### `delete`  ⚠️ write

Delete a Cloud Asset Inventory Feed.

```bash
gcloud asset feeds delete FEED_ID (--folder \| --organization \| --project)
gcloud asset feeds delete feed1 --project=p1
```

- `--folder`: Folder of the feed.
- `--organization`: Organization of the feed.
- `--project`: project of the feed. The Google Cloud project ID to use for this invocation.…

### `describe`

Describe a Cloud Asset Inventory Feed.

```bash
gcloud asset feeds describe FEED_ID (--folder \| --organization \| --project)
gcloud asset feeds describe feed1 --project=p1
```

- `--folder`: Folder of the feed.
- `--organization`: Organization of the feed.
- `--project`: project of the feed. The Google Cloud project ID to use for this invocation.…

### `list`

List Cloud Asset Inventory Feeds.

```bash
gcloud asset feeds list (--folder \| --organization \| --project)
gcloud asset feeds list --organization=org1
```

- `--folder`: Folder of the feed.
- `--project`: project of the feed. The Google Cloud project ID to use for this invocation.…
- `--organization`: Organization of the feed.

### `update`  ⚠️ write

Update an existing Cloud Asset Inventory Feed.

```bash
gcloud asset feeds update FEED_ID (--folder \| --organization \| --project)
gcloud asset feeds update feed1 --project=p1
```

- `--folder`: Folder of the feed.
- `--organization`: Organization of the feed.
- `--project`: project of the feed. The Google Cloud project ID to use for this invocation.…

Flags: `--condition-description`, `--condition-expression`, `--condition-title`, `--content-type`, `--pubsub-topic` (+13 more: `--help`)
