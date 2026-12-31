# `gcloud iam workforce-pools providers scim-tenants`

Manage IAM workforce identity pool provider SCIM tenants. Back to [index](index.md).

### `create`  ⚠️ write

Create an IAM workforce identity pool provider SCIM tenant.

```bash
gcloud iam workforce-pools providers scim-tenants create SCIM_TENANT --claim-mapping
gcloud iam workforce-pools providers scim-tenants create my-tenant --location=global --workforce-pool=my-pool --provider=my-okta-provider --claim-mapping="google.subject=user.externalId,google.group=group.externalId"
gcloud iam workforce-pools providers scim-tenants create sales-tenant --location=europe-west1 --workforce-pool=partner-pool --provider=salesforce --claim-mapping="google.subject=user.externalId,google.group=group.externalId"
```

- `--claim-mapping`: A comma-separated list of KEY=VALUE pairs defining attribute mappings.
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…

Flags: `--description`, `--display-name`

### `delete`  ⚠️ write

Delete an IAM workforce identity pool provider SCIM tenant.

```bash
gcloud iam workforce-pools providers scim-tenants delete SCIM_TENANT
gcloud iam workforce-pools providers scim-tenants delete my-tenant --location=global --workforce-pool=my-pool --provider=my-okta-provider
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…

Flags: `--hard-delete`

### `describe`

Describe an IAM workforce identity pool provider SCIM tenant.

```bash
gcloud iam workforce-pools providers scim-tenants describe SCIM_TENANT
gcloud iam workforce-pools providers scim-tenants describe my-tenant --location=global --workforce-pool=my-pool --provider=my-provider
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…

### `list`

List IAM workforce identity pool provider SCIM tenants.

```bash
gcloud iam workforce-pools providers scim-tenants list --provider
gcloud iam workforce-pools providers scim-tenants list --location=global  --workforce-pool=my-pool  --provider=my-okta-provider
gcloud iam workforce-pools providers scim-tenants list --location=global  --workforce-pool=my-pool  --provider=my-okta-provider   --show-deleted
```

- `--provider`: ID of the workforce pool provider or fully qualified identifier for the…
- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--show-deleted`: Include SCIM tenants that have been deleted.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `undelete`  ⚠️ write

Undelete an IAM workforce identity pool provider SCIM tenant.

```bash
gcloud iam workforce-pools providers scim-tenants undelete SCIM_TENANT
gcloud iam workforce-pools providers scim-tenants undelete my-tenant --location=global --workforce-pool=my-pool --provider=my-okta-provider
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…

### `update`  ⚠️ write

Update an IAM workforce identity pool provider SCIM tenant.

```bash
gcloud iam workforce-pools providers scim-tenants update SCIM_TENANT
gcloud iam workforce-pools providers scim-tenants update my-tenant --location=global --workforce-pool=my-pool --provider=my-okta-provider --display-name="Updated Tenant Name" --description="New description"
gcloud iam workforce-pools providers scim-tenants update my-tenant --location=global --workforce-pool=my-pool --provider=my-okta-provider --claim-mapping="google.subject=new_external_id,google.groups=all_groups"
```

- `--location`: The location for the workforce pool. To set the `location` attribute: *…
- `--workforce-pool`: The ID to use for the workforce pool, which becomes the final component of the…
- `--provider`: The ID to use for the workforce pool provider, which becomes the final…
- `--display-name`: Optional, user-specified display name for the SCIM tenant (max 32 characters).
- `--description`: Optional, user-specified description for the SCIM tenant (max 256 characters).

Flags: `--claim-mapping`
