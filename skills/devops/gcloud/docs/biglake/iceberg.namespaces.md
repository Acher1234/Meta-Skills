# `gcloud biglake iceberg namespaces`

Manage BigLake Iceberg REST catalog namespaces. Back to [index](index.md).

### `create`  ⚠️ write

Create a BigLake Iceberg REST namespace.

```bash
gcloud biglake iceberg namespaces create NAMESPACE
gcloud biglake iceberg namespaces create my-namespace --catalog=my-catalog
gcloud biglake iceberg namespaces create my-namespace --catalog=my-catalog --properties=key1=value1,key2=value2
```

- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…
- `--properties`: Properties associated with the namespace.

### `delete`  ⚠️ write

Delete a BigLake Iceberg REST namespace.

```bash
gcloud biglake iceberg namespaces delete NAMESPACE
gcloud biglake iceberg namespaces delete my-namespace --catalog=my-catalog
```

- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…

### `describe`

Describe a BigLake Iceberg REST namespace.

```bash
gcloud biglake iceberg namespaces describe NAMESPACE
gcloud biglake iceberg namespaces describe my-namespace --catalog=my-catalog
```

- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…

### `get-iam-policy`

Get the IAM policy for a BigLake Iceberg REST catalog namespace.

```bash
gcloud biglake iceberg namespaces get-iam-policy NAMESPACE
gcloud biglake iceberg namespaces get-iam-policy my-namespace --catalog=my-catalog
```

- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List BigLake Iceberg REST namespaces.

```bash
gcloud biglake iceberg namespaces list --catalog
gcloud biglake iceberg namespaces list --catalog=my-catalog
```

- `--catalog`: ID of the catalog or fully qualified identifier for the catalog. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a BigLake Iceberg REST catalog namespace.

```bash
gcloud biglake iceberg namespaces set-iam-policy NAMESPACE POLICY_FILE
gcloud biglake iceberg namespaces set-iam-policy my-namespace policy.json --catalog=my-catalog
```

- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…

### `update`  ⚠️ write

Update a BigLake Iceberg REST namespace.

```bash
gcloud biglake iceberg namespaces update NAMESPACE
gcloud biglake iceberg namespaces update my-namespace --catalog=my-catalog --clear-properties
gcloud biglake iceberg namespaces update my-namespace --catalog=my-catalog --update-properties=key1=value1,key2=value2
```

- `--catalog`: The Iceberg Catalog for the resource. To set the `catalog` attribute: *…
- `--clear-properties`: Clear all properties from the namespace.
- `--update-properties`: List of properties to update or add.

Flags:  (+1 more: `--help`)
