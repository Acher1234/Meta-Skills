# `gcloud service-directory namespaces`

Manage Service Directory namespaces. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Adds IAM policy binding to a namespace.

```bash
gcloud service-directory namespaces add-iam-policy-binding NAMESPACE --member --role
gcloud service-directory namespaces add-iam-policy-binding my-namespace --location=us-east1 --role=roles/owner --member=user:foo@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The name of the region for the namespace. To set the `location` attribute: *…

### `create`  ⚠️ write

Creates a namespace.

```bash
gcloud service-directory namespaces create NAMESPACE
gcloud service-directory namespaces create my-namespace --location=us-east1 --labels=a=b,c=d
```

- `--location`: The name of the region for the namespace. To set the `location` attribute: *…
- `--labels`: Resource labels associated with the namespace.

### `delete`  ⚠️ write

Deletes a namespace.

```bash
gcloud service-directory namespaces delete NAMESPACE
gcloud service-directory namespaces delete my-namespace --location=us-east1
```

- `--location`: The name of the region for the namespace. To set the `location` attribute: *…

### `describe`

Describes a namespace.

```bash
gcloud service-directory namespaces describe NAMESPACE
gcloud service-directory namespaces describe my-namespace --location=us-east1
```

- `--location`: The name of the region for the namespace. To set the `location` attribute: *…

### `get-iam-policy`

Gets IAM policy for a namespace.

```bash
gcloud service-directory namespaces get-iam-policy NAMESPACE
gcloud service-directory namespaces get-iam-policy my-namespace --location=us-east1
```

- `--location`: The name of the region for the namespace. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

Lists namespaces.

```bash
gcloud service-directory namespaces list --location
gcloud service-directory namespaces list --location=us-east1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Removes IAM policy binding from a namespace.

```bash
gcloud service-directory namespaces remove-iam-policy-binding NAMESPACE --member --role
gcloud service-directory namespaces remove-iam-policy-binding my-namespace --location=us-east1 --role=roles/owner --member=user:foo@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The name of the region for the namespace. To set the `location` attribute: *…

### `set-iam-policy`  ⚠️ write

Sets IAM policy for a namespace.

```bash
gcloud service-directory namespaces set-iam-policy NAMESPACE POLICY_FILE
gcloud service-directory namespaces set-iam-policy my-namespace --location=us-east1 policy.json
```

- `--location`: The name of the region for the namespace. To set the `location` attribute: *…

### `update`  ⚠️ write

Updates a namespace.

```bash
gcloud service-directory namespaces update NAMESPACE
gcloud service-directory namespaces update my-namespace --location=us-east1 --labels=a=b,c=d
```

- `--location`: The name of the region for the namespace. To set the `location` attribute: *…
- `--labels`: Resource labels associated with the namespace.
