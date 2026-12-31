# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine disk.

```bash
gcloud compute disks set-iam-policy DISK POLICY_FILE
gcloud compute disks set-iam-policy my-disk --zone=ZONE policy.json
```

- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
