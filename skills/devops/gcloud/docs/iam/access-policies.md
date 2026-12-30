# `gcloud iam access-policies`

Manage Access Policy resources. Back to [index](index.md).

### `create`  ⚠️ write

Create AccessPolicy instance.

```bash
gcloud iam access-policies create ACCESS_POLICY
gcloud iam access-policies create my-policy --organization=123 --location=global --details-rules=rule1.json
```

- `--location`: The location id of the accessPolicy resource. To set the `location` attribute:…
- `--organization`: The organization id of the accessPolicy resource. To set the `organization`…
- `--details-rules`: Required, A list of access policy rules. *conditions*::: The conditions that…

Flags: `--annotations`, `--async`, `--display-name`, `--etag`, `--folder`, `--validate-only`

### `delete`  ⚠️ write

Delete AccessPolicy instance.

```bash
gcloud iam access-policies delete ACCESS_POLICY
gcloud iam access-policies delete my-policy
```

- `--location`: The location id of the accessPolicy resource. To set the `location` attribute:…

Flags: `--async`, `--etag`, `--folder`, `--force`, `--organization`, `--validate-only`

### `describe`

Get AccessPolicy instance.

```bash
gcloud iam access-policies describe ACCESS_POLICY
gcloud iam access-policies describe my-policy --organization=123 --location=global
```

- `--location`: The location id of the accessPolicy resource. To set the `location` attribute:…
- `--organization`: The organization id of the accessPolicy resource. To set the `organization`…

Flags: `--folder`

### `list`

List AccessPolicy instances.

```bash
gcloud iam access-policies list --location
gcloud iam access-policies list --organization=123 --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: The organization id of the location resource. To set the `organization`…

Flags: `--filter`, `--folder`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `search-policy-bindings`

search accessPolicies.

```bash
gcloud iam access-policies search-policy-bindings ACCESS_POLICY
gcloud iam access-policies search-policy-bindings
```

- `--location`: The location id of the accessPolicy resource. To set the `location` attribute:…

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update AccessPolicy instance.

```bash
gcloud iam access-policies update ACCESS_POLICY
gcloud iam access-policies update my-policy --organization=123 --location=global --display-name=new-display-name
```

- `--location`: The location id of the accessPolicy resource. To set the `location` attribute:…
- `--organization`: The organization id of the accessPolicy resource. To set the `organization`…
- `--display-name`: The description of the access policy. Must be less than or equal to 63…

Flags: `--annotations`, `--async`, `--details-rules`, `--etag`, `--folder`, `--validate-only` (+7 more: `--help`)
