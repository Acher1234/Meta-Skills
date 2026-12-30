# `gcloud looker operations`

Manage Looker operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Looker import or export operation.

```bash
gcloud looker operations cancel OPERATION
gcloud looker operations cancel my-looker-operation
```

- `--region`: The name of the Looker region of the operation. Overrides the default…

Flags: `--endpoint-mode`

### `describe`

Show metadata for a Looker operation.

```bash
gcloud looker operations describe OPERATION
gcloud looker operations describe my-looker-operation
```

- `--region`: The name of the Looker region of the operation. Overrides the default…

Flags: `--endpoint-mode`

### `list`

List Looker operations.

```bash
gcloud looker operations list
gcloud looker operations list --limit=5
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--endpoint-mode`, `--filter`, `--page-size`, `--sort-by`, `--uri`
