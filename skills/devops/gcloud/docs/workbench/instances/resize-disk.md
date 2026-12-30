# `gcloud workbench instances`

Workbench Instances command group. Back to [instances](../instances.md).

### `resize-disk`  ⚠️ write

Resizes the workbench instance's disk.

```bash
gcloud workbench instances resize-disk INSTANCE (--boot-disk-size \| --data-disk-size)
gcloud workbench instances resize-disk example-instance --boot-disk-size=200 --location=us-central1-a
gcloud workbench instances resize-disk example-instance --data-disk-size=200 --location=us-central1-a
```

- `--boot-disk-size`: Size of boot disk in GB attached to this instance, up to a maximum of 64000 GB…
- `--data-disk-size`: Size of data disk in GB attached to this instance, up to a maximum of 64000 GB…
- `--location`: Google Cloud location of this environment…

Flags: `--async`
