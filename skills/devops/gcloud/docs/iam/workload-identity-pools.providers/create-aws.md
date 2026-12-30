# `gcloud iam workload-identity-pools providers`

Manage IAM workload identity pool providers. Back to [workload-identity-pools.providers](../workload-identity-pools.providers.md).

### `create-aws`  ⚠️ write

Create a new AWS workload identity pool provider.

```bash
gcloud iam workload-identity-pools providers create-aws PROVIDER --account-id
gcloud iam workload-identity-pools providers create-aws my-workload-identity-pool-provider --location="global" --workload-identity-pool="my-workload-identity-pool" --display-name="My workload pool provider" --description="My workload pool provider description" --disabled --attribute-mapping="google.subject=assertion.arn" --attribute-condition="true" --account-id=1234567890
```

- `--account-id`: The AWS account ID.
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--display-name`: A display name for the provider. Cannot exceed 32 characters.
- `--description`: A description for the provider. Cannot exceed 256 characters.

Flags: `--attribute-condition`, `--attribute-mapping`, `--disabled`
