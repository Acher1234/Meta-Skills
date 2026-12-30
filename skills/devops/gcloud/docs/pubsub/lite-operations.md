# `gcloud pubsub lite-operations`

Manage Pub/Sub Lite operations. Back to [index](index.md).

### `describe`

Describe a Pub/Sub Lite operation.

```bash
gcloud pubsub lite-operations describe OPERATION
gcloud pubsub lite-operations describe operation-id --location=us-central1-a
gcloud pubsub lite-operations describe projects/my-project/locations/us-central1-a/operations/operation-id
```

- `--location`: ID of the location of the Pub/Sub Lite resource. To set the `location`…

### `list`

List Pub/Sub Lite operations.

```bash
gcloud pubsub lite-operations list --location
gcloud pubsub lite-operations list --location=us-central1-a --limit=50
gcloud pubsub lite-operations list --location=us-central1-a --done=false
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--done`: Filter operations by completion status. This flag is ignored if `--filter` is…

Flags: `--filter`, `--page-size`, `--sort-by`, `--subscription`
