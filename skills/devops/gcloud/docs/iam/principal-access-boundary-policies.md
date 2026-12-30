# `gcloud iam principal-access-boundary-policies`

Manage principal access boundary policies. Back to [index](index.md).

### `create`  ⚠️ write

Create PrincipalAccessBoundaryPolicy instance.

```bash
gcloud iam principal-access-boundary-policies create PRINCIPAL_ACCESS_BOUNDARY_POLICY
gcloud iam principal-access-boundary-policies create my-policy --organization=123 --location=global
```

- `--location`: The location id of the principalAccessBoundaryPolicy resource. To set the…
- `--organization`: The organization id of the principalAccessBoundaryPolicy resource. To set the…

Flags: `--annotations`, `--async`, `--details-enforcement-version`, `--details-rules`, `--display-name`, `--etag`

### `delete`  ⚠️ write

Delete PrincipalAccessBoundaryPolicy instance.

```bash
gcloud iam principal-access-boundary-policies delete PRINCIPAL_ACCESS_BOUNDARY_POLICY
gcloud iam principal-access-boundary-policies delete my-policy --organization=123 --location=global
```

- `--location`: The location id of the principalAccessBoundaryPolicy resource. To set the…
- `--organization`: The organization id of the principalAccessBoundaryPolicy resource. To set the…

Flags: `--async`, `--etag`, `--force`

### `describe`

Get PrincipalAccessBoundaryPolicy instance.

```bash
gcloud iam principal-access-boundary-policies describe PRINCIPAL_ACCESS_BOUNDARY_POLICY
gcloud iam principal-access-boundary-policies describe my-policy --organization=123 --location=global
```

- `--location`: The location id of the principalAccessBoundaryPolicy resource. To set the…
- `--organization`: The organization id of the principalAccessBoundaryPolicy resource. To set the…

### `list`

List PrincipalAccessBoundaryPolicy instances.

```bash
gcloud iam principal-access-boundary-policies list --location
gcloud iam principal-access-boundary-policies list --organization=123 --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--organization`: The organization id of the location resource. To set the `organization`…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `search-policy-bindings`

Search Principal Access Boundary Policy Bindings.

```bash
gcloud iam principal-access-boundary-policies search-policy-bindings PRINCIPAL_ACCESS_BOUNDARY_POLICY
gcloud iam principal-access-boundary-policies search-policy-bindings my-policy --organization=123 --location=global
```

- `--location`: The location id of the principalAccessBoundaryPolicy resource. To set the…
- `--organization`: The organization id of the principalAccessBoundaryPolicy resource. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update PrincipalAccessBoundaryPolicy instance.

```bash
gcloud iam principal-access-boundary-policies update PRINCIPAL_ACCESS_BOUNDARY_POLICY
gcloud iam principal-access-boundary-policies update my-policy --organization=123 --location=global --display-name=new-display-name
```

- `--location`: The location id of the principalAccessBoundaryPolicy resource. To set the…
- `--organization`: The organization id of the principalAccessBoundaryPolicy resource. To set the…
- `--display-name`: The description of the principal access boundary policy. Must be less than or…

Flags: `--annotations`, `--async`, `--details-enforcement-version`, `--details-rules`, `--etag` (+7 more: `--help`)
