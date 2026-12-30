# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `update-kms-key`  ⚠️ write

Update the KMS key of a Hyperdisk or Persistent Disk.

```bash
gcloud compute disks update-kms-key DISK_NAME
gcloud compute disks update-kms-key example-disk-1 --zone=us-central1-a
gcloud compute disks update-kms-key example-disk-2 --zone=us-central1-a --kms-key=example-key --kms-keyring=example-key-ring --kms-location=global
```

- `--region`: Region of the disk to operate on. If not specified, you might be prompted to…
- `--zone`: Zone of the disk to operate on. If not specified and the `compute/zone`…
- `--kms-key`: ID of the key or fully qualified identifier for the key. To set the `kms-key`…
- `--kms-keyring`: The KMS keyring of the key. To set the `kms-keyring` attribute: * provide the…
- `--kms-location`: The Google Cloud location for the key. To set the `kms-location` attribute: *…

Flags: `--kms-project`
