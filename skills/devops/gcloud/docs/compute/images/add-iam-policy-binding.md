# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Compute Engine image.

```bash
gcloud compute images add-iam-policy-binding IMAGE --member --role
gcloud compute images add-iam-policy-binding my-image --member='user:test-user@gmail.com' --role='roles/editor'
gcloud compute images add-iam-policy-binding my-image --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`
