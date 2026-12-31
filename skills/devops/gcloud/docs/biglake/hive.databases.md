# `gcloud biglake hive databases`

Manage BigLake Hive databases. Back to [index](index.md).

### `create`  ⚠️ write

Creates a BigLake Hive database.

```bash
gcloud biglake hive databases create DATABASE
gcloud biglake hive databases create my-database --catalog=my-catalog
gcloud biglake hive databases create my-database --catalog=my-catalog --location-uri=gs://my-bucket --description="My new database" --parameters=key1=value1,key2=value2
```

- `--catalog`: Name of the Hive catalog to use. To set the `catalog` attribute: * provide the…
- `--location-uri`: The Cloud Storage location path where the database data will be stored.…
- `--description`: Description of the Hive database.
- `--parameters`: Additional parameters associated with the database.

### `delete`  ⚠️ write

Deletes a BigLake Hive database.

```bash
gcloud biglake hive databases delete DATABASE
gcloud biglake hive databases delete my-database --catalog=my-catalog
```

- `--catalog`: Name of the Hive catalog to use. To set the `catalog` attribute: * provide the…

### `describe`

Describes a BigLake Hive database.

```bash
gcloud biglake hive databases describe DATABASE
gcloud biglake hive databases describe my-database --catalog=my-catalog
```

- `--catalog`: Name of the Hive catalog to use. To set the `catalog` attribute: * provide the…

### `get-iam-policy`

Get the IAM policy for a BigLake Hive catalog database.

```bash
gcloud biglake hive databases get-iam-policy DATABASE
gcloud biglake hive databases get-iam-policy my-database --catalog=my-catalog
```

- `--catalog`: The Hive Catalog for the resource. To set the `catalog` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List BigLake Hive databases in a catalog.

```bash
gcloud biglake hive databases list --catalog
gcloud biglake hive databases list --catalog=my-catalog
```

- `--catalog`: ID of the hive_catalog or fully qualified identifier for the hive_catalog. To…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a BigLake Hive catalog database.

```bash
gcloud biglake hive databases set-iam-policy DATABASE POLICY_FILE
gcloud biglake hive databases set-iam-policy my-database policy.json --catalog=my-catalog
```

- `--catalog`: The Hive Catalog for the resource. To set the `catalog` attribute: * provide…

### `update`  ⚠️ write

Updates a BigLake Hive database.

```bash
gcloud biglake hive databases update DATABASE
gcloud biglake hive databases update my-database --catalog=my-catalog --location-uri=gs://my-bucket/new-location --description="Updated description" --parameters=key1=value1,key2=value2
```

- `--catalog`: Name of the Hive catalog to use. To set the `catalog` attribute: * provide the…
- `--location-uri`: The Cloud Storage location path where the database exists. Format:…
- `--description`: The description of the Hive database.
- `--parameters`: Additional parameters associated with the Hive database.
