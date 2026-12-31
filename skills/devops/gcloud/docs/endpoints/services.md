# `gcloud endpoints services`

Manage Services. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a service.

```bash
gcloud endpoints services add-iam-policy-binding SERVICE --member --role
gcloud endpoints services add-iam-policy-binding my-service --member='user:test-user@example.com' --role='roles/servicemanagement.serviceConsumer'
gcloud endpoints services add-iam-policy-binding my-service --member='serviceAccount:my-iam-account@my-project.iam.gserviceaccount.com' --role='roles/servicemanagement.serviceConsumer'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…

### `check-iam-policy`  ⚠️ write

Returns information about a principal's permissions on a service.

```bash
gcloud endpoints services check-iam-policy SERVICE
```

### `delete`  ⚠️ write

Deletes a service from Google Service Management.

```bash
gcloud endpoints services delete SERVICE
```

Flags: `--async`

### `deploy`  ⚠️ write

Deploys a service configuration for the given service name.

```bash
gcloud endpoints services deploy SERVICE_CONFIG_FILE …
```

Flags: `--async`, `--force`, `--validate-only`

### `describe`

Describes a service given a service name.

```bash
gcloud endpoints services describe SERVICE
```

### `get-iam-policy`

Describes the IAM policy for a service.

```bash
gcloud endpoints services get-iam-policy SERVICE
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List services for a project.

```bash
gcloud endpoints services list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from a service.

```bash
gcloud endpoints services remove-iam-policy-binding SERVICE --member --role
gcloud endpoints services remove-iam-policy-binding my-service --member='user:test-user@gmail.com' --role='roles/servicemanagement.serviceConsumer'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.

### `undelete`  ⚠️ write

Undeletes a service configuration that was previously deleted.

```bash
gcloud endpoints services undelete SERVICE
```

Flags: `--async`
