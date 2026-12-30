# `gcloud iam workload-identity-pools providers`

Manage IAM workload identity pool providers. Back to [workload-identity-pools.providers](../workload-identity-pools.providers.md).

### `update-aws`  ⚠️ write

Update an AWS workload identity pool provider.

```bash
gcloud iam workload-identity-pools providers update-aws PROVIDER
gcloud iam workload-identity-pools providers update-aws --location="global" --workload-identity-pool="my-workload-identity-pool" --display-name="My workload pool provider" --description="My workload pool provider description" --disabled --attribute-mapping="google.subject=assertion.arn" --attribute-condition="true" --account-id=1234567890
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--display-name`: A display name for the provider. Cannot exceed 32 characters.
- `--description`: A description for the provider. Cannot exceed 256 characters.
- `--disabled`: Whether the provider is disabled. You cannot use a disabled provider to…

Flags: `--account-id`, `--attribute-condition`, `--attribute-mapping`
