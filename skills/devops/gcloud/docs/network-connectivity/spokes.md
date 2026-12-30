# `gcloud network-connectivity spokes`

Manage Network Connectivity Center spokes. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a spoke.

```bash
gcloud network-connectivity spokes delete SPOKE
gcloud network-connectivity spokes delete myspoke --region=us-central1
```

- `--region`: A Google Cloud region. To see the names of regions, see [Viewing a list of…

Flags: `--async`, `--global`

### `describe`

Describe a spoke.

```bash
gcloud network-connectivity spokes describe SPOKE
gcloud network-connectivity spokes describe myspoke --region=us-central1
```

- `--region`: A Google Cloud region. To see the names of regions, see [Viewing a list of…

Flags: `--global`

### `list`

List spokes.

```bash
gcloud network-connectivity spokes list
gcloud network-connectivity spokes list --region=us-central1
gcloud network-connectivity spokes list
```

- `--region`: A Google Cloud region. To see the names of regions, see [Viewing a list of…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--sort-by`
