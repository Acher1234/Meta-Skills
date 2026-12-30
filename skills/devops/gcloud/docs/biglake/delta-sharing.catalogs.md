# `gcloud biglake delta-sharing catalogs`

Biglake Delta Sharing Catalogs. Back to [index](index.md).

### `create`  ⚠️ write

Create a BigLake Delta Sharing catalog.

```bash
gcloud biglake delta-sharing catalogs create CATALOG --location
gcloud biglake delta-sharing catalogs create my-catalog --location=us-central1 --kms-key=projects/my-project/locations/us-central1/keyRings/my-ring/cryptoKeys/my-key
```

- `--location`: The location of the catalog.
- `--kms-key`: Cloud KMS key name for encryption of resources in the catalog.

Flags: `--cross-cloud-cache`, `--refresh-interval`, `--service-directory-name`

### `delete`  ⚠️ write

Delete a BigLake Delta Sharing catalog.

```bash
gcloud biglake delta-sharing catalogs delete CATALOG
```

### `describe`

Describe a BigLake Delta Sharing catalog.

```bash
gcloud biglake delta-sharing catalogs describe CATALOG
```

### `list`

List BigLake Delta Sharing catalogs.

```bash
gcloud biglake delta-sharing catalogs list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a BigLake Delta Sharing catalog.

```bash
gcloud biglake delta-sharing catalogs update CATALOG
gcloud biglake delta-sharing catalogs update my-catalog --kms-key=projects/my-project/locations/us-central1/keyRings/my-ring/cryptoKeys/my-new-key
```

- `--kms-key`: Cloud KMS key name for encryption of resources in the catalog.

Flags: `--connector-endpoint`, `--cross-cloud-cache`, `--invitation-code`, `--invitation-url`, `--refresh-interval`, `--service-directory-name` (+1 more: `--help`)
