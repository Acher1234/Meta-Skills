# `gcloud workbench instances`

Workbench Instances command group. Back to [instances](../instances.md).

### `rollback`  ⚠️ write

Rolls back a workbench instance.

```bash
gcloud workbench instances rollback INSTANCE --target-snapshot
gcloud workbench instances rollback example-instance target-snapshot=projects/example-project/global/snapshots/aorlbjvpavvf --location=us-central1-a
```

- `--target-snapshot`: The saved snapshot to rollback to.
- `--location`: Google Cloud location of this environment…

Flags: `--async`
