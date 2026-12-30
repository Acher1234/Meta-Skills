# `gcloud workbench instances`

Workbench Instances command group. Back to [instances](../instances.md).

### `restore`  ⚠️ write

Restores the workbench instance to a snapshot state.

```bash
gcloud workbench instances restore INSTANCE --snapshot --snapshot-project
gcloud workbench instances restore example-instance --snapshot-project=example-project --snapshot=example-snapshot --location=us-west1-a
```

- `--snapshot`: The snapshot name to be restored from.
- `--snapshot-project`: The project id of the snapshot to be restored from.
- `--location`: Google Cloud location of this environment…

Flags: `--async`
