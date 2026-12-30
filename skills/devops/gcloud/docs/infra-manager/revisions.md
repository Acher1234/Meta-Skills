# `gcloud infra-manager revisions`

Manage Revision resources. Back to [index](index.md).

### `describe`

Describe revisions.

```bash
gcloud infra-manager revisions describe REVISION
gcloud infra-manager revisions describe projects/p1/locations/us-central1/deployments/example-deployment/revisions/r-0
```

- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--deployment`

### `export-statefile`  ⚠️ write

Export a terraform state file.

```bash
gcloud infra-manager revisions export-statefile REVISION
gcloud infra-manager revisions export-statefile projects/p1/locations/l1/deployments/d1/revisions/r-0
```

- `--location`: The Cloud location for the revision. To set the `location` attribute: *…

Flags: `--deployment`

### `list`

List revisions.

```bash
gcloud infra-manager revisions list --deployment
gcloud infra-manager revisions list --deployment=projects/p1/locations/l1/deployments/d1
```

- `--deployment`: ID of the deployment or fully qualified identifier for the deployment. To set…
- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
