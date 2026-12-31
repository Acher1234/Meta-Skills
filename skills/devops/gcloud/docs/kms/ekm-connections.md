# `gcloud kms ekm-connections`

Create and manage ekm connections. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding for a kms ekm connection.

```bash
gcloud kms ekm-connections add-iam-policy-binding EKM_CONNECTION --member --role
gcloud kms ekm-connections add-iam-policy-binding laplace --location='global' --member='user:test-user@gmail.com' --role='roles/editor'
gcloud kms ekm-connections add-iam-policy-binding laplace --location='global' --member='user:test-user@gmail.com' --role='roles/editor' --condition='expression=request.time < timestamp("2023-01-01T00:00:00Z"),title=expires_end_of_2022,description=Expires at midnight on 2022-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a new ekm connection.

```bash
gcloud kms ekm-connections create EKM_CONNECTION --hostname --server-certificates-files --service-directory-service
```

- `--hostname`: The hostname of the EKM replica used at TLS and HTTP layers.
- `--server-certificates-files`: A list of filenames of leaf server certificates used to authenticate HTTPS…
- `--service-directory-service`: The resource name of the Service Directory service pointing to an EKM replica.
- `--location`: The Google Cloud location for the ekmconnection. To set the `location`…

Flags: `--crypto-space-path`, `--endpoint-filter`, `--key-management-mode`

### `describe`

Get metadata for an ekmconnection.

```bash
gcloud kms ekm-connections describe EKM_CONNECTION
```

- `--location`: The Google Cloud location for the ekmconnection. To set the `location`…

### `get-iam-policy`

Get the IAM policy for an ekm connection.

```bash
gcloud kms ekm-connections get-iam-policy EKM_CONNECTION
gcloud kms ekm-connections get-iam-policy --location=my-location my-ekmconnection
```

- `--location`: The location of the resource. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List ekmconnections within a location.

```bash
gcloud kms ekm-connections list --location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding for a kms ekm connection.

```bash
gcloud kms ekm-connections remove-iam-policy-binding EKM_CONNECTION --member --role
gcloud kms ekm-connections remove-iam-policy-binding laplace --location='global' --member='user:test-user@gmail.com' --role='roles/editor'
gcloud kms ekm-connections remove-iam-policy-binding laplace --location='global' --member='user:test-user@gmail.com' --role='roles/editor' --condition='expression=request.time < timestamp("2023-01-01T00:00:00Z"),title=expires_end_of_2022,description=Expires at midnight on 2022-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--location`: The location of the resource. To set the `location` attribute: * provide the…
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy binding for a KMS ekm connection.

```bash
gcloud kms ekm-connections set-iam-policy EKM_CONNECTION POLICY_FILE
gcloud kms ekm-connections set-iam-policy laplace policy.json --location=global
```

- `--location`: The location of the resource. To set the `location` attribute: * provide the…

### `update`  ⚠️ write

Update an ekmconnection.

```bash
gcloud kms ekm-connections update EKM_CONNECTION
```

- `--location`: The Google Cloud location for the ekmconnection. To set the `location`…

Flags: `--crypto-space-path`, `--endpoint-filter`, `--hostname`, `--key-management-mode`, `--server-certificates-files`, `--service-directory-service`
