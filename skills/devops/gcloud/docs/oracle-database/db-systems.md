# `gcloud oracle-database db-systems`

Manage Db System resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new DbSystem.

```bash
gcloud oracle-database db-systems create DB_SYSTEM --display-name --odb-subnet
gcloud oracle-database db-systems create my-db-system --location=us-east4 --display-name="my db system" --properties-db-home-db-version=xx.0.0.0 --properties-db-system-initial-storage-size=1000 --properties-shape=VM.FOO
gcloud oracle-database db-systems create my-db-system --location=us-east4 --display-name="my db system" --properties-db-home-db-version=xx.0.0.0 --properties-db-system-initial-storage-size=1000 --properties-shape=VM.FOO --database-pluggable-id=my-pdb-id --database-pluggable-name=my_pdb_name
```

- `--odb-subnet`: ID of the odbSubnet or fully qualified identifier for the odbSubnet. To set…
- `--display-name`: The display name for the System db. The name does not have to be unique within…
- `--location`: For resources [db_system, odb-network, odb-subnet], provides fallback value…
- `--properties-shape`: Shape of DB System.
- `--database-pluggable-id`: The ID of the pluggable database associated with the Database. The ID must be…

Flags: `--async`, `--data-collection-options-is-diagnostics-events-enabled`, `--data-collection-options-is-incident-logs-enabled`, `--database-admin-password`, `--database-admin-password-secret-version`, `--database-character-set`, `--database-db-home-name`, `--database-db-name`, `--database-db-unique-name`, `--database-id`, `--database-name`, `--database-ncharacter-set`, `--database-pluggable-name`, `--database-tde-wallet-password`, `--database-tde-wallet-password-secret-version`, `--db-backup-config-auto-enabled`, `--db-backup-config-auto-full-day`, `--db-backup-config-auto-full-window`, `--db-backup-config-auto-incremental-window`, `--db-backup-config-deletion-policy` (+27 more: `--help`)

### `delete`  ⚠️ write

Delete a DbSystem.

```bash
gcloud oracle-database db-systems delete DB_SYSTEM
gcloud oracle-database db-systems delete my-db-system --location=us-east4
```

- `--location`: The location id of the dbSystem resource. To set the `location` attribute: *…

Flags: `--async`, `--request-id`

### `describe`

Get details of a DbSystem.

```bash
gcloud oracle-database db-systems describe DB_SYSTEM
gcloud oracle-database db-systems describe my-db-system --location=us-east4
```

- `--location`: The location id of the dbSystem resource. To set the `location` attribute: *…

### `list`

List all DbSystems.

```bash
gcloud oracle-database db-systems list --location
gcloud oracle-database db-systems list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update labels of a DbSystem.

```bash
gcloud oracle-database db-systems update DB_SYSTEM
gcloud oracle-database db-systems update my-dbsystem --location=us-east4 --update-labels=env=prod,team=oasis
gcloud oracle-database db-systems update my-dbsystem --location=us-east4 --remove-labels=team
```

- `--location`: The location id of the dbSystem resource. To set the `location` attribute: *…
- `--update-labels`: Update labels value or add key value pair. The labels or tags associated with…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--async`, `--labels`, `--request-id` (+1 more: `--help`)
