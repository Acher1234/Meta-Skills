# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `create`  ⚠️ write

Create Compute Engine persistent disks.

```bash
gcloud compute disks create DISK_NAME …
gcloud compute disks create my-disk-1 my-disk-2 --zone=us-east1-a
```

- `--region`: Region of the disks to create. If not specified, you might be prompted to…
- `--zone`: Zone of the disks to create. If not specified and the `compute/zone` property…

Flags: `--access-mode`, `--architecture`, `--confidential-compute`, `--csek-key-file`, `--description`, `--guest-os-features`, `--image`, `--image-family`, `--image-family-scope`, `--image-project`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--licenses`, `--primary-disk`, `--primary-disk-project`, `--primary-disk-region`, `--primary-disk-zone` (+16 more: `--help`)
