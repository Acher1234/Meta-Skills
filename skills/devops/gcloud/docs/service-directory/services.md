# `gcloud service-directory services`

Manage Service Directory services. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Adds IAM policy binding to a service.

```bash
gcloud service-directory services add-iam-policy-binding SERVICE --member --role
gcloud service-directory services add-iam-policy-binding my-service --namespace=my-namespace --location=us-east1 --role=roles/owner --member=user:foo@gmail.com
```

- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--member`: The principal to add the binding for. Should be of the form…
- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…

### `create`  ⚠️ write

Creates a service.

```bash
gcloud service-directory services create SERVICE
gcloud service-directory services create my-service --namespace=my-namespace --location=us-east1 --annotations=a=b,c=d
```

- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…
- `--annotations`: Annotations for the service. Annotations take the form of key/value string…

### `delete`  ⚠️ write

Deletes a service.

```bash
gcloud service-directory services delete SERVICE
gcloud service-directory services delete my-service --namespace=my-namespace --location=us-east1
```

- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…

### `describe`

Describes a service.

```bash
gcloud service-directory services describe SERVICE
gcloud service-directory services describe my-service --namespace=my-namespace --location=us-east1
```

- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…

### `get-iam-policy`

Gets IAM policy for a service.

```bash
gcloud service-directory services get-iam-policy SERVICE
gcloud service-directory services get-iam-policy my-service --namespace=my-namespace --location=us-east1
```

- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

Lists services.

```bash
gcloud service-directory services list --namespace
gcloud service-directory services list --namespace=my-namespace --location=us-east1
```

- `--namespace`: ID of the namespace or fully qualified identifier for the namespace. To set…
- `--location`: The name of the region for the namespace. To set the `location` attribute: *…

Flags: `--filter`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Removes IAM policy binding from a service.

```bash
gcloud service-directory services remove-iam-policy-binding SERVICE --member --role
gcloud service-directory services remove-iam-policy-binding my-service --namespace=my-namespace --location=us-east1 --role=roles/owner --member=user:foo@gmail.com
```

- `--role`: The role to remove the principal from.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…

### `resolve`  ⚠️ write

Resolves a service.

```bash
gcloud service-directory services resolve SERVICE
gcloud service-directory services resolve my-service --namespace=my-namespace --location=us-east1
```

- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…

Flags: `--endpoint-filter`, `--max-endpoints`

### `set-iam-policy`  ⚠️ write

Sets IAM policy for a service.

```bash
gcloud service-directory services set-iam-policy SERVICE POLICY_FILE
gcloud service-directory services set-iam-policy my-service --namespace=my-namespace --location=us-east1 policy.json
```

- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…

### `update`  ⚠️ write

Updates a service.

```bash
gcloud service-directory services update SERVICE
gcloud service-directory services update my-service --namespace=my-namespace --location=us-east1 --annotations=a=b,c=d
```

- `--location`: The name of the region for the service. To set the `location` attribute: *…
- `--namespace`: The name of the namespace for the service. To set the `namespace` attribute: *…
- `--annotations`: Annotations for the service. Annotations take the form of key/value string…
