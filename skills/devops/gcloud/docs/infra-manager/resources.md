# `gcloud infra-manager resources`

List or describe resources under a Revision. Back to [index](index.md).

### `describe`

Describe resources.

```bash
gcloud infra-manager resources describe RESOURCE
gcloud infra-manager resources describe projects/p1/locations/us-central1/deployments/example-deployment/revisions/r-0/resources/compute-resource
```

- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--deployment`, `--revision`

### `list`

List resources.

```bash
gcloud infra-manager resources list --revision
gcloud infra-manager resources list --revision=projects/p1/locations/l1/deployments/d1/revisions/r-0
```

- `--revision`: ID of the revision or fully qualified identifier for the revision. To set the…
- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--deployment`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
