# `gcloud container hub packages resource-bundles`

Commands for managing Package Rollouts Resource Bundles. Back to [index](index.md).

### `create`  ⚠️ write

Create Package Rollouts Resource Bundle.

```bash
gcloud container hub packages resource-bundles create NAME
gcloud container hub packages resource-bundles create cert-manager --location=us-central1
```

- `--location`: Google Cloud zone or region.

Flags: `--description`

### `delete`  ⚠️ write

Delete Package Rollouts Resource Bundle.

```bash
gcloud container hub packages resource-bundles delete NAME
gcloud container hub packages resource-bundles delete cert-manager --location=us-central1
```

- `--location`: Google Cloud zone or region.

Flags: `--force`

### `describe`

Describe Package Rollouts Resource Bundle.

```bash
gcloud container hub packages resource-bundles describe NAME
gcloud container hub packages resource-bundles describe cert-manager --location=us-central1
```

- `--location`: Google Cloud zone or region.

### `list`

List Package Rollouts Resource Bundles.

```bash
gcloud container hub packages resource-bundles list
gcloud container hub packages resource-bundles list --location=us-central1
```

- `--location`: Google Cloud zone or region.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update Package Rollouts Resource Bundle.

```bash
gcloud container hub packages resource-bundles update NAME
gcloud container hub packages resource-bundles update cert-manager --location=us-central1 ...
```

- `--location`: Google Cloud zone or region.

Flags: `--description`
