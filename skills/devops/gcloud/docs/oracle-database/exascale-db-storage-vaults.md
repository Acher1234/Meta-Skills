# `gcloud oracle-database exascale-db-storage-vaults`

Manage Exascale Db Storage Vault resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new ExascaleDbStorageVault.

```bash
gcloud oracle-database exascale-db-storage-vaults create EXASCALE_DB_STORAGE_VAULT --display-name --exascale-db-storage-details-total-size-gbs
gcloud oracle-database exascale-db-storage-vaults create my-vault --location=us-east4 --display-name="my vault" --total-size-gbs=1000
```

- `--exascale-db-storage-details-total-size-gbs`: The total storage allocation for the ExascaleDbStorageVault, in gigabytes (GB).
- `--display-name`: The display name for the ExascaleDbStorageVault. The name does not have to be…
- `--location`: For resources [exadata-infrastructure, exascale_db_storage_vault], provides…

Flags: `--async`, `--exadata-infrastructure`, `--gcp-oracle-zone`, `--labels`, `--properties-additional-flash-cache-percent`, `--properties-description`, `--request-id`

### `delete`  ⚠️ write

Delete an ExascaleDbStorageVault.

```bash
gcloud oracle-database exascale-db-storage-vaults delete EXASCALE_DB_STORAGE_VAULT
gcloud oracle-database exascale-db-storage-vaults delete my-vault --location=us-east4
```

- `--location`: The location id of the exascaleDbStorageVault resource. To set the `location`…

Flags: `--async`, `--request-id`

### `describe`

Get details of a ExascaleDbStorageVault.

```bash
gcloud oracle-database exascale-db-storage-vaults describe EXASCALE_DB_STORAGE_VAULT
gcloud oracle-database exascale-db-storage-vaults describe my-vault --location=us-east4
```

- `--location`: The location id of the exascaleDbStorageVault resource. To set the `location`…

### `list`

List all ExascaleDbStorageVaults.

```bash
gcloud oracle-database exascale-db-storage-vaults list --location
gcloud oracle-database exascale-db-storage-vaults list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update labels of an ExascaleDbStorageVault.

```bash
gcloud oracle-database exascale-db-storage-vaults update EXASCALE_DB_STORAGE_VAULT
gcloud oracle-database exascale-db-storage-vaults update my-vault --location=us-east4 --update-labels=env=prod,team=oasis
gcloud oracle-database exascale-db-storage-vaults update my-vault --location=us-east4 --remove-labels=team
```

- `--location`: The location id of the exascaleDbStorageVault resource. To set the `location`…
- `--update-labels`: Update labels value or add key value pair. The labels or tags associated with…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--async`, `--labels`, `--request-id` (+1 more: `--help`)
