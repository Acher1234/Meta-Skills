# `gcloud biglake iceberg catalogs`

Manage BigLake Iceberg REST catalogs. Back to [index](index.md).

### `create`  ⚠️ write

Create a BigLake Iceberg REST catalog.

```bash
gcloud biglake iceberg catalogs create CATALOG --catalog-type
gcloud biglake iceberg catalogs create my-catalog-bucket --catalog-type=gcs-bucket
gcloud biglake iceberg catalogs create my-catalog-bucket --catalog-type=gcs-bucket --credential-mode=vended-credentials
```

- `--catalog-type`: Catalog type to create the catalog with. _CATALOG_TYPE_ must be one of:…
- `--credential-mode`: Credential mode to create the catalog with. _CREDENTIAL_MODE_ must be one of:…

Flags: `--cross-cloud-cache`, `--default-location`, `--description`, `--federated-catalog-identity-mode`, `--federated-catalog-type`, `--glue-aws-region`, `--glue-aws-role-arn`, `--glue-warehouse`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--metadata-service-directory-name`, `--namespace-filters`, `--primary-location`, `--refresh-interval`, `--restricted-locations`, `--secret-name`, `--service-directory-name`, `--snowflake-account-identifier` (+7 more: `--help`)

### `delete`  ⚠️ write

Delete a BigLake Iceberg REST catalog.

```bash
gcloud biglake iceberg catalogs delete CATALOG
```

### `describe`

Describe a BigLake Iceberg REST catalog.

```bash
gcloud biglake iceberg catalogs describe CATALOG
```

### `failover`  ⚠️ write

Failover a BigLake Iceberg REST catalog.

```bash
gcloud biglake iceberg catalogs failover CATALOG --primary-replica
```

- `--primary-replica`: The primary replica region to failover to.

Flags: `--conditional-failover-replication-time`, `--validate-only`

### `get-iam-policy`

Get the IAM policy for a BigLake Iceberg REST catalog.

```bash
gcloud biglake iceberg catalogs get-iam-policy CATALOG
gcloud biglake iceberg catalogs get-iam-policy my-catalog
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List BigLake Iceberg REST catalogs.

```bash
gcloud biglake iceberg catalogs list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a BigLake Iceberg REST catalog.

```bash
gcloud biglake iceberg catalogs set-iam-policy CATALOG POLICY_FILE
gcloud biglake iceberg catalogs set-iam-policy my-catalog policy.json
```

### `update`  ⚠️ write

Update a BigLake Iceberg REST catalog.

```bash
gcloud biglake iceberg catalogs update CATALOG
gcloud biglake iceberg catalogs update my-catalog --description="updated description"
gcloud biglake iceberg catalogs update my-lakehouse-catalog --catalog-type=lakehouse --restricted-locations=gs://my-bucket1,gs://my-bucket2
```

- `--description`: Description of the resource.
- `--catalog-type`: Catalog type to update the catalog with. Currently only updating to a BigLake…
- `--restricted-locations`: Additional Google Cloud Storage buckets and locations (e.g.,…

Flags: `--credential-mode`, `--cross-cloud-cache`, `--federated-catalog-identity-mode`, `--glue-aws-role-arn`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--metadata-service-directory-name`, `--namespace-filters`, `--refresh-interval`, `--secret-name`, `--service-directory-name`, `--snowflake-role`, `--unity-service-principal-application-id` (+1 more: `--help`)
