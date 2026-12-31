# `gcloud infra-manager resource-changes`

Manage resource change resources. Back to [index](index.md).

### `describe`

Describe resource changes.

```bash
gcloud infra-manager resource-changes describe RESOURCE_CHANGE
gcloud infra-manager resource-changes describe projects/p1/locations/us-central1/previews/pr1/resourceChanges/rc
```

- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--preview`

### `list`

List resource changes.

```bash
gcloud infra-manager resource-changes list --preview
gcloud infra-manager resource-changes list --preview=projects/p1/locations/us-central1/previews/pr1
```

- `--preview`: ID of the preview or fully qualified identifier for the preview. To set the…
- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
