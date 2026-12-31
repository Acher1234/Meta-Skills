# `gcloud agent-registry findings`

Manage Finding resources. Back to [index](index.md).

### `describe`

Get details of a finding.

```bash
gcloud agent-registry findings describe FINDING
gcloud agent-registry findings describe my-finding --location=us-central1
```

- `--location`: The location id of the finding resource. To set the `location` attribute: *…

Flags: `--endpoint-mode`

### `list`

List findings.

```bash
gcloud agent-registry findings list --location
gcloud agent-registry findings list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
