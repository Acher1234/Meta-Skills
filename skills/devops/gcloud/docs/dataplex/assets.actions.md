# `gcloud dataplex assets actions`

Manage Dataplex asset resource actions. Back to [index](index.md).

### `list`

List Dataplex asset actions.

```bash
gcloud dataplex assets actions list --asset
gcloud dataplex assets actions list --project=test-project --location=us-central1 --lake=test-lake --zone=test-zone --asset=test-asset
```

- `--asset`: ID of the asset or fully qualified identifier for the asset. To set the…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--zone`: Identifier of the Dataplex zone resource. To set the `zone` attribute: *…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
