# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `snapshot`  ⚠️ write

Create snapshots of Compute Engine persistent disks.

```bash
gcloud compute disks snapshot DISK_NAME …
gcloud compute disks snapshot test --zone=us-central1-a --snapshot-names=snapshot-test --description="This is an example snapshot"
```

- `--region`: Region of the disks to operate on. If not specified, you might be prompted to…
- `--zone`: Zone of the disks to operate on. If not specified and the `compute/zone`…
- `--snapshot-names`: Names to assign to the created snapshots. Without this option, the name of…
- `--description`: Text to describe the snapshots being created.

Flags: `--async`, `--chain-name`, `--csek-key-file`, `--guest-flush`, `--labels`, `--storage-location`
