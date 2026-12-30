# `gcloud filestore operations`

Read and manipulate Filestore operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Filestore operation.

```bash
gcloud filestore operations cancel OPERATION
gcloud filestore operations cancel NAME --zone=us-central1-c
gcloud filestore operations cancel NAME --location=us-central1
```

- `--zone`: The zone of the operation. To set the `zone` attribute: * provide the argument…
- `--location`: Location of the Cloud Filestore instance/operation.

### `describe`

Describe a Filestore operation.

```bash
gcloud filestore operations describe OPERATION
gcloud filestore operations describe NAME --location=us-central1-c
```

- `--zone`: The zone of the operation. To set the `zone` attribute: * provide the argument…
- `--location`: Location of the Cloud Filestore instance/operation.

### `list`

List all Filestore operations.

```bash
gcloud filestore operations list
gcloud filestore operations list --limit=5 --sort-by=~name
```

- `--location`: Location of the Cloud Filestore instance/operation.
- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--filter`, `--page-size`, `--uri`
