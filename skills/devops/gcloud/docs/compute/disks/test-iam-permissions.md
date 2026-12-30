# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `test-iam-permissions`

Test IAM permissions for a Compute Engine disk.

```bash
gcloud compute disks test-iam-permissions DISK --permissions
gcloud compute disks test-iam-permissions my-disk --permissions=compute.disks.getIamPolicy
```

- `--permissions`: Permissions to be tested.
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
