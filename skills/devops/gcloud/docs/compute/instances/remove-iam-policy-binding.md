# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a Compute Engine instance.

```bash
gcloud compute instances remove-iam-policy-binding INSTANCE --member --role
gcloud compute instances remove-iam-policy-binding my-instance --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
gcloud compute instances remove-iam-policy-binding my-instance --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`
