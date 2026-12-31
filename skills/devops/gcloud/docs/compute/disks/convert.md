# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `convert`  ⚠️ write

Convert a Compute Engine Persistent Disk volume to a Hyperdisk volume.

```bash
gcloud compute disks convert DISK_NAME --target-disk-type
gcloud compute disks convert my-disk-1 --zone=ZONE --target-disk-type=hyperdisk-balanced
```

- `--target-disk-type`: Specifies the type of Hyperdisk to convert to, for example, to convert a…
- `--region`: Region of the disk to operate on. If not specified, you might be prompted to…
- `--zone`: Zone of the disk to operate on. If not specified and the `compute/zone`…

Flags: `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`
