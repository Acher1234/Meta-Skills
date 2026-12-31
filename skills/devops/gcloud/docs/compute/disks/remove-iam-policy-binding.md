# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Compute Engine disk.

```bash
gcloud compute disks remove-iam-policy-binding DISK --member --role
gcloud compute disks remove-iam-policy-binding my-disk --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
gcloud compute disks remove-iam-policy-binding my-disk --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`
