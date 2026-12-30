# `gcloud managed-kafka operations`

View Managed Service for Apache Kafka operations. Back to [index](index.md).

### `describe`

Describe a Managed Service for Apache Kafka operation.

```bash
gcloud managed-kafka operations describe OPERATION
gcloud managed-kafka operations describe myoperation --location=us-central1
```

- `--location`: ID of the location of the Managed Service for Apache Kafka resource. See…

### `list`

List all Managed Service for Apache Kafka operations in a given location.

```bash
gcloud managed-kafka operations list --location
gcloud managed-kafka operations list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
