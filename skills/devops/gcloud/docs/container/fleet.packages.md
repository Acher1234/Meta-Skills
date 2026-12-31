# `gcloud container fleet packages`

Manage Fleet Packages resources. Back to [index](index.md).

### `create`  ⚠️ write

Create Package Rollouts Fleet Package.

```bash
gcloud container fleet packages create NAME --source
gcloud container fleet packages create cert-manager-app --source=source.yaml
```

- `--source`: Source file containing Fleet Package configuration.
- `--location`: Google Cloud zone or region.

### `delete`  ⚠️ write

Delete Package Rollouts Fleet Package.

```bash
gcloud container fleet packages delete FLEET_PACKAGE
gcloud container fleet packages delete cert-manager-app --location=us-central1
```

- `--location`: Google Cloud zone or region for the fleet-package. To set the `location`…

Flags: `--force`

### `describe`

Describe Package Rollouts Fleet Package.

```bash
gcloud container fleet packages describe FLEET_PACKAGE
gcloud container fleet packages describe cert-manager-app --location=us-central1
```

- `--location`: Google Cloud zone or region for the fleet-package. To set the `location`…

Flags: `--show-cluster-status`

### `list`

List Package Rollouts Fleet Packages.

```bash
gcloud container fleet packages list
gcloud container fleet packages list --location=us-central1
```

- `--location`: Google Cloud zone or region.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update Package Rollouts Fleet Package.

```bash
gcloud container fleet packages update FLEET_PACKAGE --source
gcloud container fleet packages update cert-manager-app --source=my_source.yaml
```

- `--source`: Source file containing Fleet Package configuration.
- `--location`: Google Cloud zone or region for the fleet-package. To set the `location`…
