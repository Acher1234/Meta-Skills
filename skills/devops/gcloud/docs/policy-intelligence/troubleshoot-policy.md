# `gcloud policy-intelligence troubleshoot-policy`

Troubleshoot IAM policies. Back to [index](index.md).

### `iam`  ⚠️ write

Troubleshoot IAM allow and deny policies.

```bash
gcloud policy-intelligence troubleshoot-policy iam RESOURCE --permission --principal-email
gcloud policy-intelligence troubleshoot-policy iam //cloudresourcemanager.googleapis.com/projects/my-project
gcloud policy-intelligence troubleshoot-policy iam //cloudresourcemanager.googleapis.com/projects/my-project         --principal-email=my-user@example.com         --permission=compute.images.get         --resource-name=//compute.googleapis.com/projects/my-project/zones/images/my-image'        --resource-service='compute.googleapis.com'         --resource-type='compute.googleapis.com/Image'         --destination-ip='192.2.2.2'--destination-port=8080 --request-time='2023-01-01T00:00:00Z'
```

- `--principal-email`: Email address that identifies the principal to check. Only Google Accounts and…
- `--permission`: IAM permission to check. The permssion can be in the `v1` or `v2` format. For…
- `--resource-name`: The resource name value to use when checking conditional bindings. For…
- `--resource-service`: The resource service value to use when checking conditional bindings. For…
- `--resource-type`: The resource type value to use when checking conditional bindings. For…

Flags: `--destination-ip`, `--destination-port`, `--request-time`
