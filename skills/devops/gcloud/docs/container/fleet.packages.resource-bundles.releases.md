# `gcloud container fleet packages resource-bundles releases`

Commands for managing Package Rollouts Releases. Back to [index](index.md).

### `create`  ⚠️ write

Create Package Rollouts Release.

```bash
gcloud container fleet packages resource-bundles releases create --resource-bundle --source --version
gcloud container fleet packages resource-bundles releases create --version=v1.0.0 --resource-bundle=my-bundle --source=<SOURCE_PATH>
```

- `--version`: Version of the Release to create.
- `--resource-bundle`: Resource Bundle name.
- `--source`: Source file or directory to create the Release from. e.g.…
- `--location`: Google Cloud zone or region.

Flags: `--lifecycle`

### `delete`  ⚠️ write

Delete Package Rollouts Release.

```bash
gcloud container fleet packages resource-bundles releases delete RELEASE --resource-bundle
gcloud container fleet packages resource-bundles releases delete v1.0.0 --location=us-central1 --resource-bundle=cert-manager
```

- `--resource-bundle`: Resource Bundle name.
- `--location`: Google Cloud zone or region.

Flags: `--force`

### `describe`

Describe Package Rollouts Release.

```bash
gcloud container fleet packages resource-bundles releases describe RELEASE --resource-bundle
gcloud container fleet packages resource-bundles releases describe v1.0.0 --location=us-central1 --resource-bundle=cert-manager
```

- `--resource-bundle`: Resource Bundle name.
- `--location`: Google Cloud zone or region.

### `list`

List Releases of a Resource Bundle.

```bash
gcloud container fleet packages resource-bundles releases list --resource-bundle
gcloud container fleet packages resource-bundles releases list --resource-bundle=cert-manager --location=us-central1
```

- `--resource-bundle`: Resource Bundle name.
- `--location`: Google Cloud zone or region.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update Package Rollouts Release.

```bash
gcloud container fleet packages resource-bundles releases update RELEASE --resource-bundle
gcloud container fleet packages resource-bundles releases update --version=v1.0.0 --resource-bundle=my-bundle --lifecycle=PUBLISHED
```

- `--resource-bundle`: Resource Bundle name.
- `--location`: Google Cloud zone or region.
- `--lifecycle`: Lifecycle of the Release.
