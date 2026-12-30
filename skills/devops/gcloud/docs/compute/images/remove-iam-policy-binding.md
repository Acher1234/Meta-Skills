# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Compute Engine image.

```bash
gcloud compute images remove-iam-policy-binding IMAGE --member --role
gcloud compute images remove-iam-policy-binding my-image --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
gcloud compute images remove-iam-policy-binding my-image --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`
