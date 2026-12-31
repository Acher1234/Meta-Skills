# `gcloud compute instances`

Read and manipulate Compute Engine virtual machine instances. Back to [instances](../instances.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Compute Engine instance.

```bash
gcloud compute instances add-iam-policy-binding INSTANCE --member --role
gcloud compute instances add-iam-policy-binding my-instance --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
gcloud compute instances add-iam-policy-binding my-instance --zone=ZONE --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--zone`: The name of the Google Compute Engine zone. To set the `zone` attribute: *…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`
