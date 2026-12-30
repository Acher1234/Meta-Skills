# `gcloud biglake hive tables`

Manage BigLake Hive catalog tables. Back to [index](index.md).

### `create`  ⚠️ write

Create a BigLake Hive table.

```bash
gcloud biglake hive tables create TABLE --file
gcloud biglake hive tables create my_table --database=my-database --catalog=my-catalog --file=table_creation.json
```

- `--file`: Path to a JSON or YAML file containing the Hive table definition. The format…
- `--database`: The Hive Database for the resource. To set the `database` attribute: * provide…
- `--catalog`: The Hive Catalog for the resource. To set the `catalog` attribute: * provide…

### `delete`  ⚠️ write

Deletes a BigLake Hive table.

```bash
gcloud biglake hive tables delete TABLE
gcloud biglake hive tables delete my-table --database=my-database --catalog=my-catalog
```

- `--database`: Name of the Hive database to use. To set the `database` attribute: * provide…
- `--catalog`: Name of the Hive catalog to use. To set the `catalog` attribute: * provide the…

### `describe`

Describes a BigLake Hive table.

```bash
gcloud biglake hive tables describe TABLE
gcloud biglake hive tables describe my-table --database=my-database --catalog=my-catalog
```

- `--database`: Name of the Hive database to use. To set the `database` attribute: * provide…
- `--catalog`: Name of the Hive catalog to use. To set the `catalog` attribute: * provide the…

### `get-iam-policy`

Get the IAM policy for a BigLake Hive catalog table.

```bash
gcloud biglake hive tables get-iam-policy TABLE
gcloud biglake hive tables get-iam-policy my-table --catalog=my-catalog --database=my-database
```

- `--catalog`: The Hive Catalog for the resource. To set the `catalog` attribute: * provide…
- `--database`: The Hive Database for the resource. To set the `database` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List BigLake Hive tables in a database.

```bash
gcloud biglake hive tables list --database
gcloud biglake hive tables list --database=my-database --catalog=my-catalog
```

- `--database`: ID of the hive_database or fully qualified identifier for the hive_database.…
- `--catalog`: Name of the Hive catalog to use. To set the `catalog` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a BigLake Hive catalog table.

```bash
gcloud biglake hive tables set-iam-policy TABLE POLICY_FILE
gcloud biglake hive tables set-iam-policy my-table policy.json --catalog=my-catalog --database=my-database
```

- `--catalog`: The Hive Catalog for the resource. To set the `catalog` attribute: * provide…
- `--database`: The Hive Database for the resource. To set the `database` attribute: * provide…

### `update`  ⚠️ write

Update a BigLake Hive table.

```bash
gcloud biglake hive tables update TABLE
gcloud biglake hive tables update my_table --database=my-database --catalog=my-catalog --description="New description" --location-uri="gs://my-bucket/my-database/my_table_new_location"
gcloud biglake hive tables update my_table --database=my-database --catalog=my-catalog --columns-from-file=columns.yaml
```

- `--database`: The Hive Database for the resource. To set the `database` attribute: * provide…
- `--catalog`: The Hive Catalog for the resource. To set the `catalog` attribute: * provide…
- `--description`: Description of the Hive table.
- `--location-uri`: The Cloud Storage location path where the table's data will be stored. Format:…
- `--columns-from-file`: Path to a JSON or YAML file containing the new columns list. The format must…

Flags: `--parameters`
