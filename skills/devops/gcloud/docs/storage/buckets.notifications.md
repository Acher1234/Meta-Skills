# `gcloud storage buckets notifications`

Manage Cloud Storage bucket notifications. Back to [index](index.md).

### `create`  ⚠️ write

Create a notification configuration on a bucket.

```bash
gcloud storage buckets notifications create URL
gcloud storage buckets notifications create gs://example-bucket
gcloud storage buckets notifications create --payload-format=none gs://example-bucket
```

- `--payload-format`: Specifies the payload format of notification messages. Notification details…

Flags: `--custom-attributes`, `--event-types`, `--object-prefix`, `--skip-topic-setup`, `--topic`

### `delete`  ⚠️ write

Delete notification configurations from a bucket.

```bash
gcloud storage buckets notifications delete URLS …
gcloud storage buckets notifications delete projects/_/buckets/example-bucket/notificationConfigs/3
gcloud storage buckets notifications delete gs://example-bucket
```

### `describe`

Show metadata for a notification configuration.

```bash
gcloud storage buckets notifications describe URL
gcloud storage buckets notifications describe projects/_/buckets/example-bucket/notificationConfigs/3
```

### `list`

List the notification configurations belonging to a given bucket.

```bash
gcloud storage buckets notifications list [URLS …]
gcloud storage buckets notifications list gs://example-bucket
gcloud storage buckets notifications list gs://example-*
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
