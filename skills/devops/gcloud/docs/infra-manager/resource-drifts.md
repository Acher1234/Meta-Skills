# `gcloud infra-manager resource-drifts`

Manage resource drift resources. Back to [index](index.md).

### `describe`

Describe resource drifts.

```bash
gcloud infra-manager resource-drifts describe RESOURCE_DRIFT
gcloud infra-manager resource-drifts describe projects/p1/locations/us-central1/previews/pr1/resourceDrifts/rd
```

- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--preview`

### `list`

List resource drifts.

```bash
gcloud infra-manager resource-drifts list --preview
gcloud infra-manager resource-drifts list --preview=projects/p1/locations/us-central1/previews/pr1
```

- `--preview`: ID of the preview or fully qualified identifier for the preview. To set the…
- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
