# `gcloud biglake iceberg tables`

Manage BigLake Iceberg REST catalog tables. Back to [index](index.md).

### `create`  ⚠️ write

Create a BigLake Iceberg table.

```bash
gcloud biglake iceberg tables create --namespace --create-from-file
gcloud biglake iceberg tables create --namespace=my-namespace --catalog=my-catalog --create-from-file=table_creation.json
```

- `--namespace`: ID of the namespace or fully qualified identifier for the namespace. To set…
- `--create-from-file`: Path to a JSON file containing the table creation request. The format must…
- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…

### `delete`  ⚠️ write

Delete a BigLake Iceberg table.

```bash
gcloud biglake iceberg tables delete TABLE
gcloud biglake iceberg tables delete my-table --namespace=my-namespace --catalog=my-catalog
```

- `--namespace`: The Iceberg Namespace for the resource. To set the `namespace` attribute: *…
- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…

### `describe`

Describe a BigLake Iceberg table.

```bash
gcloud biglake iceberg tables describe TABLE
gcloud biglake iceberg tables describe my-table --namespace=my-namespace --catalog=my-catalog
```

- `--namespace`: The Iceberg Namespace for the resource. To set the `namespace` attribute: *…
- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…

Flags: `--snapshots`

### `get-iam-policy`

Get the IAM policy for a BigLake Iceberg REST catalog table.

```bash
gcloud biglake iceberg tables get-iam-policy TABLE
gcloud biglake iceberg tables get-iam-policy my-table --catalog=my-catalog --namespace=my-namespace
```

- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…
- `--namespace`: The Iceberg Namespace for the resource. To set the `namespace` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List BigLake Iceberg REST tables.

```bash
gcloud biglake iceberg tables list --namespace
gcloud biglake iceberg tables list --namespace=my-namespace --catalog=my-catalog
```

- `--namespace`: ID of the namespace or fully qualified identifier for the namespace. To set…
- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `register`  ⚠️ write

Register a BigLake Iceberg table.

```bash
gcloud biglake iceberg tables register TABLE --metadata-location
gcloud biglake iceberg tables register my-table --namespace=my-namespace --catalog=my-catalog --metadata-location=gs://my-bucket/metadata.json
gcloud biglake iceberg tables register my-table --namespace=my-namespace --catalog=my-catalog --metadata-location=gs://my-bucket/metadata.json --overwrite
```

- `--metadata-location`: Metadata location of the table.
- `--namespace`: The Iceberg Namespace for the resource. To set the `namespace` attribute: *…
- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…
- `--overwrite`: Overwrite the table if it already exists.

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a BigLake Iceberg REST catalog table.

```bash
gcloud biglake iceberg tables set-iam-policy TABLE POLICY_FILE
gcloud biglake iceberg tables set-iam-policy my-table policy.json --catalog=my-catalog --namespace=my-namespace
```

- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…
- `--namespace`: The Iceberg Namespace for the resource. To set the `namespace` attribute: *…

### `update`  ⚠️ write

Update a BigLake Iceberg table.

```bash
gcloud biglake iceberg tables update TABLE
gcloud biglake iceberg tables update my-table --namespace=my-namespace --catalog=my-catalog --update-properties=key1=value1,key2=value2
gcloud biglake iceberg tables update my-table --namespace=my-namespace --catalog=my-catalog --remove-properties=key1,key2
```

- `--namespace`: The Iceberg Namespace for the resource. To set the `namespace` attribute: *…
- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…
- `--update-properties`: List of properties to update or add.
- `--remove-properties`: List of properties to remove.

Flags:  (+1 more: `--help`)
