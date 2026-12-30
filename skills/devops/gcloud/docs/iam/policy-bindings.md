# `gcloud iam policy-bindings`

Manage PolicyBinding instances. Back to [index](index.md).

### `create`  ⚠️ write

Create PolicyBinding instance.

```bash
gcloud iam policy-bindings create POLICY_BINDING --policy
gcloud iam policy-bindings create my-binding --organization=123 --location=global \
```

- `--policy`: The resource name of the policy to be bound. The binding parent and policy…
- `--location`: The location id of the policyBinding resource. To set the `location`…
- `--organization`: The organization id of the policyBinding resource. To set the `organization`…

Flags: `--annotations`, `--async`, `--condition-description`, `--condition-expression`, `--condition-location`, `--condition-title`, `--display-name`, `--etag`, `--folder`, `--policy-kind`, `--target-principal-set`, `--target-resource`

### `delete`  ⚠️ write

Delete PolicyBinding instance.

```bash
gcloud iam policy-bindings delete POLICY_BINDING
gcloud iam policy-bindings delete my-binding --organization=123 --location=global
```

- `--location`: The location id of the policyBinding resource. To set the `location`…
- `--organization`: The organization id of the policyBinding resource. To set the `organization`…

Flags: `--async`, `--etag`, `--folder`

### `describe`

Get PolicyBinding instance.

```bash
gcloud iam policy-bindings describe POLICY_BINDING
gcloud iam policy-bindings describe my-binding --organization=123 --location=global
```

- `--location`: The location id of the policyBinding resource. To set the `location`…
- `--organization`: The organization id of the policyBinding resource. To set the `organization`…

Flags: `--folder`

### `list`

List PolicyBinding instances.

```bash
gcloud iam policy-bindings list --location
gcloud iam policy-bindings list --project=my-project --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `search-target-policy-bindings`

Search policy bindings by target.

```bash
gcloud iam policy-bindings search-target-policy-bindings --location --target
gcloud iam policy-bindings search-target-policy-bindings --organization=123 --location=global --target=//cloudresourcemanager.googleapis.com/organizations/ORGANIZATION_ID
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--target`: The target resource, which is bound to the policy in the binding. Format: *…
- `--organization`: The organization id of the location resource. To set the `organization`…

Flags: `--filter`, `--folder`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update PolicyBinding instance.

```bash
gcloud iam policy-bindings update POLICY_BINDING
gcloud iam policy-bindings update my-binding --organization=123 --location=global --display-name=new-display-name
```

- `--location`: The location id of the policyBinding resource. To set the `location`…
- `--organization`: The organization id of the policyBinding resource. To set the `organization`…
- `--display-name`: The description of the policy binding. Must be less than or equal to 63…

Flags: `--annotations`, `--async`, `--condition-description`, `--condition-expression`, `--condition-location`, `--condition-title`, `--etag`, `--folder` (+4 more: `--help`)
