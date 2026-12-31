# `gcloud transfer operations`

Manage transfer operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a transfer operation.

```bash
gcloud transfer operations cancel NAME
gcloud transfer operations cancel OPERATION-NAME
```

### `describe`

Get configuration and latest transfer operation details.

```bash
gcloud transfer operations describe NAME
gcloud transfer operations describe OPERATION-NAME
```

### `list`

List Transfer Service transfer operations.

```bash
gcloud transfer operations list
gcloud transfer operations list
gcloud transfer operations list --operation-statuses=failed
```

- `--operation-statuses`: List only transfer operations with the statuses you specify. Options include…

Flags: `--expand-table`, `--job-names`, `--limit`, `--operation-names`, `--page-size`

### `monitor`  ⚠️ write

Track progress in real time for a transfer operation.

```bash
gcloud transfer operations monitor NAME
gcloud transfer operations monitor OPERATION-NAME
gcloud transfer operations describe OPERATION-NAME
```

### `pause`  ⚠️ write

Pause a currently running transfer operation.

```bash
gcloud transfer operations pause NAME
gcloud transfer operations pause OPERATION-NAME
```

### `resume`  ⚠️ write

Resume a currently paused transfer operation.

```bash
gcloud transfer operations resume NAME
gcloud transfer operations resume OPERATION-NAME
```
