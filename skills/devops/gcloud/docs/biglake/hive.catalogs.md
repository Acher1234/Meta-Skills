# `gcloud biglake hive catalogs`

Manage BigLake Hive catalogs. Back to [index](index.md).

### `create`  ⚠️ write

Create a BigLake Hive catalog.

```bash
gcloud biglake hive catalogs create CATALOG --location-uri --primary-location
gcloud biglake hive catalogs create my-catalog --location-uri=gs://my-bucket --primary-location=us-central1
gcloud biglake hive catalogs create my-catalog --location-uri=gs://my-bucket --primary-location=us-central1 --description="My new catalog"
```

- `--location-uri`: The Cloud Storage location path where the catalog data will be stored. Format:…
- `--primary-location`: Google Cloud region that specifies where the catalog metadata is stored, e.g.…
- `--description`: Description of the Hive catalog.

### `delete`  ⚠️ write

Delete a BigLake Hive catalog.

```bash
gcloud biglake hive catalogs delete CATALOG
gcloud biglake hive catalogs delete my-catalog
```

### `describe`

Describe a BigLake Hive catalog.

```bash
gcloud biglake hive catalogs describe CATALOG
gcloud biglake hive catalogs describe my-catalog
```

### `get-iam-policy`

Get the IAM policy for a BigLake Hive catalog.

```bash
gcloud biglake hive catalogs get-iam-policy CATALOG
gcloud biglake hive catalogs get-iam-policy my-catalog
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List BigLake Hive catalogs.

```bash
gcloud biglake hive catalogs list
gcloud biglake hive catalogs list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a BigLake Hive catalog.

```bash
gcloud biglake hive catalogs set-iam-policy CATALOG POLICY_FILE
gcloud biglake hive catalogs set-iam-policy my-catalog policy.json
```

### `update`  ⚠️ write

Update a BigLake Hive catalog.

```bash
gcloud biglake hive catalogs update CATALOG
gcloud biglake hive catalogs update my-catalog --description="My updated catalog"
```

- `--description`: Description of the Hive catalog.
