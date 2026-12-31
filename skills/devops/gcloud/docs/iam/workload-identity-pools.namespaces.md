# `gcloud iam workload-identity-pools namespaces`

Manage IAM workload identity pool namespaces. Back to [index](index.md).

### `create`  ⚠️ write

Create a workload identity pool namespace.

```bash
gcloud iam workload-identity-pools namespaces create NAMESPACE
gcloud iam workload-identity-pools namespaces create my-namespace --location="global" --workload-identity-pool="my-workload-identity-pool" --description="My namespace description" --disabled
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--description`: A description of the namespace.
- `--disabled`: Whether the namespace is disabled. If disabled, credentials may no longer be…

Flags: `--async`

### `delete`  ⚠️ write

Delete a workload identity pool namespace.

```bash
gcloud iam workload-identity-pools namespaces delete NAMESPACE
gcloud iam workload-identity-pools namespaces delete my-namespace --location="global" --workload-identity-pool="my-workload-identity-pool"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…

Flags: `--async`

### `describe`

Describe a workload identity pool namespace.

```bash
gcloud iam workload-identity-pools namespaces describe NAMESPACE
gcloud iam workload-identity-pools namespaces describe my-namespace --location="global" --workload-identity-pool="my-workload-identity-pool"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…

### `list`

List workload identity pool namespaces.

```bash
gcloud iam workload-identity-pools namespaces list --workload-identity-pool
gcloud iam workload-identity-pools namespaces list --workload-identity-pool="my-workload-identity-pool" --location="global" --show-deleted
```

- `--workload-identity-pool`: ID of the workload identity pool or fully qualified identifier for the…
- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--show-deleted`: Whether to return soft-deleted resources.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `undelete`  ⚠️ write

Undelete a workload identity pool namespace.

```bash
gcloud iam workload-identity-pools namespaces undelete NAMESPACE
gcloud iam workload-identity-pools namespaces undelete my-namespace --location="global" --workload-identity-pool="my-workload-identity-pool"
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…

Flags: `--async`

### `update`  ⚠️ write

Update workload identity pool namespace.

```bash
gcloud iam workload-identity-pools namespaces update NAMESPACE
gcloud iam workload-identity-pools namespaces update my-namespace --location="global" --workload-identity-pool="my-workload-identity-pool" --description="My namespace description" --disabled
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…
- `--workload-identity-pool`: The ID to use for the pool, which becomes the final component of the resource…
- `--description`: A description of the namespace.
- `--disabled`: Whether the namespace is disabled. If disabled, credentials may no longer be…

Flags: `--async`
