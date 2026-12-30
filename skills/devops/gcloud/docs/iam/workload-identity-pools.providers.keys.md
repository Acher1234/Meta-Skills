# `gcloud iam workload-identity-pools providers keys`

Manage IAM workload identity pool provider keys. Back to [index](index.md).

### `create`  ⚠️ write

Create a new workload identity pool provider key.

```bash
gcloud iam workload-identity-pools providers keys create KEY --spec --use
gcloud iam workload-identity-pools providers keys create my-key --location="global" --workload-identity-pool="my-workload-identity-pool" --provider="my-provider" --use="ENCRYPTION" --spec="RSA_4096"
```

- `--use`: The purpose of the key. _USE_ must be one of: *encryption*,…
- `--spec`: The specifications for the key. _SPEC_ must be one of: *key-spec-unspecified*,…
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--provider`: The ID for the provider, which becomes the final component of the resource…

Flags: `--async`

### `delete`  ⚠️ write

Delete a workload identity pool provider key.

```bash
gcloud iam workload-identity-pools providers keys delete KEY
gcloud iam workload-identity-pools providers keys delete my-key --location="global" --workload-identity-pool="my-workload-identity-pool" --provider="my-provider"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--provider`: The ID for the provider, which becomes the final component of the resource…

Flags: `--async`

### `describe`

Describe a workload identity pool provider key.

```bash
gcloud iam workload-identity-pools providers keys describe KEY
gcloud iam workload-identity-pools providers keys describe my-key --location="global" --workload-identity-pool="my-workload-identity-pool" --provider="my-provider"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--provider`: The ID for the provider, which becomes the final component of the resource…

### `list`

List workload identity pool provider keys.

```bash
gcloud iam workload-identity-pools providers keys list --provider
gcloud iam workload-identity-pools providers keys list --workload-identity-pool="my-workload-identity-pool" --provider="my-provider" --location="global" --show-deleted
```

- `--provider`: ID of the workload identity pool provider or fully qualified identifier for…
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--show-deleted`: Whether to return soft-deleted resources.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `undelete`  ⚠️ write

Undelete a workload identity pool provider key.

```bash
gcloud iam workload-identity-pools providers keys undelete KEY
gcloud iam workload-identity-pools providers keys undelete my-key --location="global" --workload-identity-pool="my-workload-identity-pool" --provider="my-provider"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--provider`: The ID for the provider, which becomes the final component of the resource…

Flags: `--async`
