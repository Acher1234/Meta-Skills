# `gcloud iam workforce-pools providers scim-tenants tokens`

Manage IAM workforce identity pool provider SCIM tenant tokens. Back to [index](index.md).

### `create`  ⚠️ write

Create an IAM workforce identity pool provider SCIM tenant token.

```bash
gcloud iam workforce-pools providers scim-tenants tokens create TOKEN
gcloud iam workforce-pools providers scim-tenants tokens create my-token --location=global --workforce-pool=my-pool --provider=my-provider --scim-tenant=my-tenant
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…
- `--scim-tenant`: The ID for the SCIM tenant, which becomes the final component of the resource…

Flags: `--display-name`

### `delete`  ⚠️ write

Delete an IAM workforce identity pool provider SCIM tenant token.

```bash
gcloud iam workforce-pools providers scim-tenants tokens delete TOKEN
gcloud iam workforce-pools providers scim-tenants tokens delete my-token --location=global --workforce-pool=my-pool --provider=my-provider --scim-tenant=my-tenant
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…
- `--scim-tenant`: The ID for the SCIM tenant, which becomes the final component of the resource…

### `describe`

Describe an IAM workforce identity pool provider SCIM tenant token.

```bash
gcloud iam workforce-pools providers scim-tenants tokens describe TOKEN
gcloud iam workforce-pools providers scim-tenants tokens describe my-token --location=global --workforce-pool=my-pool --provider=my-provider --scim-tenant=my-tenant
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…
- `--scim-tenant`: The ID for the SCIM tenant, which becomes the final component of the resource…

### `list`

List IAM workforce identity pool provider SCIM tenant tokens.

```bash
gcloud iam workforce-pools providers scim-tenants tokens list --scim-tenant
gcloud iam workforce-pools providers scim-tenants tokens list --location=global --workforce-pool=my-pool --provider=my-provider --scim-tenant=my-tenant
gcloud iam workforce-pools providers scim-tenants tokens list --location=global --workforce-pool=my-pool --provider=my-provider --scim-tenant=my-tenant --show-deleted
```

- `--scim-tenant`: ID of the workforce pool provider scim tenant or fully qualified identifier…
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…
- `--show-deleted`: Include soft-deleted tokens in the results.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update an IAM workforce identity pool provider SCIM tenant token.

```bash
gcloud iam workforce-pools providers scim-tenants tokens update TOKEN --display-name
gcloud iam workforce-pools providers scim-tenants tokens update my-token --location=global --workforce-pool=my-pool --provider=my-provider --scim-tenant=my-tenant --display-name="New display name"
```

- `--display-name`: Optional, user-specified display name for the SCIM token (max 32 characters).
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…
- `--scim-tenant`: The ID for the SCIM tenant, which becomes the final component of the resource…
