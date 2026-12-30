# `gcloud iap web`

Manage IAP web policies. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to an IAP IAM resource.

```bash
gcloud iap web add-iam-policy-binding --member --role
gcloud iap web add-iam-policy-binding --resource-type=IAP_IAM_RESOURCE --member='user:test-user@gmail.com' --role='roles/editor'
gcloud iap web add-iam-policy-binding --resource-type=IAP_IAM_RESOURCE --member='user:test-user@gmail.com' --role='roles/editor' --region=REGION
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: Region name. Not applicable for `resource-type=app-engine`. Required when…
- `--resource-type`: Resource type of the IAP resource. _RESOURCE_TYPE_ must be one of:…

Flags: `--agent`, `--condition`, `--condition-from-file`, `--endpoint`, `--mcp-server`, `--service`, `--version`

### `disable`  ⚠️ write

Disable Cloud Identity-Aware Proxy (Cloud IAP) on an IAP resource.

```bash
gcloud iap web disable
gcloud iap web disable --resource-type=app-engine
gcloud iap web disable --resource-type=backend-services --service=SERVICE_ID
```

- `--region`: Region name. Not applicable for `app-engine`. Optional when `resource-type` is…
- `--resource-type`: Resource type of the IAP resource. _RESOURCE_TYPE_ must be one of:…
- `--service`: Service name. Required with `--resource-type=backend-services`.

### `enable`  ⚠️ write

Enable Cloud Identity-Aware Proxy (Cloud IAP) on an IAP resource.

```bash
gcloud iap web enable
gcloud iap web enable --resource-type=app-engine --oauth2-client-id=CLIENT_ID --oauth2-client-secret=SECRET
gcloud iap web enable --resource-type=backend-services --oauth2-client-id=CLIENT_ID --oauth2-client-secret=SECRET --service=SERVICE_ID
```

- `--region`: Region name. Not applicable for `app-engine`. Optional when `resource-type` is…
- `--resource-type`: Resource type of the IAP resource. _RESOURCE_TYPE_ must be one of:…
- `--oauth2-client-id`: OAuth 2.0 client ID to use.
- `--oauth2-client-secret`: OAuth 2.0 client secret to use.
- `--service`: Service name. Required with `--resource-type=backend-services`.

### `get-iam-policy`

Get IAM policy for an IAP IAM resource.

```bash
gcloud iap web get-iam-policy
gcloud iap web get-iam-policy
gcloud iap web get-iam-policy --project=PROJECT_ID
```

- `--region`: Region name. Not applicable for `resource-type=app-engine`. Required when…

Flags: `--agent`, `--endpoint`, `--filter`, `--limit`, `--mcp-server`, `--page-size`, `--resource-type`, `--service`, `--sort-by`, `--version`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from an IAP IAM resource.

```bash
gcloud iap web remove-iam-policy-binding --member --role
gcloud iap web remove-iam-policy-binding --resource-type=IAP_IAM_RESOURCE --member='user:test-user@gmail.com' --role='roles/editor'
gcloud iap web remove-iam-policy-binding --resource-type=IAP_IAM_RESOURCE --member='user:test-user@gmail.com' --role='roles/editor' --region=REGION
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: Region name. Not applicable for `resource-type=app-engine`. Required when…
- `--resource-type`: Resource type of the IAP resource. _RESOURCE_TYPE_ must be one of:…

Flags: `--agent`, `--all`, `--condition`, `--condition-from-file`, `--endpoint`, `--mcp-server`, `--service`, `--version`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for an IAP IAM resource.

```bash
gcloud iap web set-iam-policy POLICY_FILE
gcloud iap web set-iam-policy POLICY_FILE
gcloud iap web set-iam-policy POLICY_FILE --project=PROJECT_ID
```

- `--region`: Region name. Not applicable for `resource-type=app-engine`. Required when…

Flags: `--agent`, `--endpoint`, `--mcp-server`, `--resource-type`, `--service`, `--version`
