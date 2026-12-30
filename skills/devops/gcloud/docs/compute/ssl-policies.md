# `gcloud compute ssl-policies`

List, create, delete and update Compute Engine SSL policies. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Compute Engine SSL policy.

```bash
gcloud compute ssl-policies add-iam-policy-binding SSL_POLICY --member --role
gcloud compute ssl-policies add-iam-policy-binding my-ssl-policy --region=REGION         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
gcloud compute ssl-policies add-iam-policy-binding my-ssl-policy --global         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser' $ gcloud compute ssl-policies add-iam-policy-binding my-ssl-policy         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Region of the SSL policy to operate on. Overrides the default *compute/region*…
- `--global`: If set, the SSL policy is global.

### `create`  ⚠️ write

Create a new Compute Engine SSL policy.

```bash
gcloud compute ssl-policies create SSL_POLICY
gcloud compute ssl-policies create my-ssl-policy --profile=CUSTOM --min-tls-version=1.2 --custom-features=TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384,TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
```

- `--region`: Region of the SSL policy to create. Overrides the default *compute/region*…
- `--profile`: SSL policy profile. Changing profile from CUSTOM to…
- `--min-tls-version`: Minimum TLS version. _MIN_TLS_VERSION_ must be one of: *1.0*::: TLS 1.0.…
- `--custom-features`: Comma-separated list of custom SSL/TLS cryptographic features to enable for…

Flags: `--description`, `--global`, `--post-quantum-key-exchange`

### `delete`  ⚠️ write

Delete Compute Engine SSL policies.

```bash
gcloud compute ssl-policies delete SSL_POLICY …
```

- `--region`: Region of the SSL policies to delete. Overrides the default *compute/region*…

Flags: `--global`

### `describe`

Describe a Compute Engine ssl policy.

```bash
gcloud compute ssl-policies describe SSL_POLICY
```

- `--region`: Region of the SSL policy to describe. Overrides the default *compute/region*…

Flags: `--global`

### `get-iam-policy`

Get the IAM policy for a Compute Engine SSL policy.

```bash
gcloud compute ssl-policies get-iam-policy SSL_POLICY
gcloud compute ssl-policies get-iam-policy my-ssl-policy --region=REGION
gcloud compute ssl-policies get-iam-policy my-ssl-policy --global
```

- `--region`: Region of the SSL policy to operate on. Overrides the default *compute/region*…
- `--global`: If set, the SSL policy is global.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Google Compute Engine SSL policies.

```bash
gcloud compute ssl-policies list [NAME …]
gcloud compute ssl-policies list
gcloud compute ssl-policies list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `list-available-features`

List available features that can be specified in an SSL policy.

```bash
gcloud compute ssl-policies list-available-features
```

- `--region`: If provided, only features for the given region are shown.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Compute Engine SSL policy.

```bash
gcloud compute ssl-policies remove-iam-policy-binding SSL_POLICY --member --role
gcloud compute ssl-policies remove-iam-policy-binding my-ssl-policy --region=REGION         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
gcloud compute ssl-policies remove-iam-policy-binding my-ssl-policy --global         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser' $ gcloud compute ssl-policies remove-iam-policy-binding my-ssl-policy         --member='user:test-user@gmail.com'         --role='roles/compute.loadBalancerServiceUser'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Region of the SSL policy to operate on. Overrides the default *compute/region*…
- `--global`: If set, the SSL policy is global.

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine SSL policy.

```bash
gcloud compute ssl-policies set-iam-policy SSL_POLICY POLICY_FILE
gcloud compute ssl-policies set-iam-policy my-ssl-policy policy.json --region=REGION
gcloud compute ssl-policies set-iam-policy my-ssl-policy policy.json --global
```

- `--region`: Region of the SSL policy to operate on. Overrides the default *compute/region*…
- `--global`: If set, the SSL policy is global.

### `update`  ⚠️ write

Update a Compute Engine SSL policy.

```bash
gcloud compute ssl-policies update SSL_POLICY
gcloud compute ssl-policies update my-ssl-policy --profile=CUSTOM --custom-features=TLS_ECDHE_ECDSA_WITH_AES_256_GCM_SHA384,TLS_ECDHE_RSA_WITH_AES_256_GCM_SHA384
```

- `--region`: Region of the SSL policy to patch. Overrides the default *compute/region*…
- `--profile`: SSL policy profile. Changing profile from CUSTOM to…
- `--custom-features`: Comma-separated list of custom SSL/TLS cryptographic features to enable for…

Flags: `--global`, `--min-tls-version`, `--post-quantum-key-exchange`
