# `gcloud source-manager operations`

Manage Secure Source Manager operations. Back to [index](index.md).

### `describe`

Describe a Secure Source Manager operation.

```bash
gcloud source-manager operations describe OPERATION
gcloud source-manager operations describe my-operation --region=us-central1
```

- `--region`: Secure Source Manager location. To set the `region` attribute: * provide the…

Flags: `--endpoint-mode`

### `list`

List Secure Source Manager operations.

```bash
gcloud source-manager operations list --region
gcloud source-manager operations list --region=us-central1
```

- `--region`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
