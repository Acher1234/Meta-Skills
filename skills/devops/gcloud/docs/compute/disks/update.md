# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `update`  ⚠️ write

Update a Compute Engine Hyperdisk or Persistent Disk.

```bash
gcloud compute disks update DISK_NAME
gcloud compute disks update example-disk --zone=us-central1-a --update-labels=k0=value1,k1=value2 --remove-labels=k3 ``k0'' and ``k1'' are added as new labels if not already present.
gcloud compute disks list --filter='labels.k1:value2'
```

- `--region`: Region of the disk to update. If not specified, you might be prompted to…
- `--zone`: Zone of the disk to update. If not specified and the `compute/zone` property…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--access-mode`, `--append-licenses`, `--provisioned-iops`, `--provisioned-throughput`, `--replace-license`, `--size` (+4 more: `--help`)
