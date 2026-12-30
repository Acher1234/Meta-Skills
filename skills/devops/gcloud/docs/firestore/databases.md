# `gcloud firestore databases`

Manage Creation of Cloud Firestore in Native mode Database. Back to [index](index.md).

### `clone`  ⚠️ write

Clone a Google Cloud Firestore database from another.

```bash
gcloud firestore databases clone --destination-database --snapshot-time --source-database
```

- `--destination-database`: Destination database to clone to. Destination database will be created in the…
- `--snapshot-time`: Snapshot time at which to clone. This must be a whole minute, in the past, and…
- `--source-database`: The source database to clone from. For example, to clone from database…

Flags: `--encryption-type`, `--kms-key-name`, `--tags`

### `connection-string`  ⚠️ write

Prints the mongo connection string for the given Firestore database.

```bash
gcloud firestore databases connection-string --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

Flags: `--auth`, `--validate`

### `create`  ⚠️ write

Create a Google Cloud Firestore database via Firestore API.

```bash
gcloud firestore databases create --location
```

- `--location`: The location to operate on. Available locations are listed at…

Flags: `--concurrency-mode`, `--database`, `--delete-protection`, `--edition`, `--enable-firestore-data-access`, `--enable-mongodb-compatible-data-access`, `--enable-pitr`, `--enable-realtime-updates`, `--kms-key-name`, `--tags`, `--type`

### `delete`  ⚠️ write

Delete a Google Cloud Firestore database.

```bash
gcloud firestore databases delete --database
```

- `--database`: The database to operate on.

Flags: `--etag`

### `describe`

Describes information about a Cloud Firestore database.

```bash
gcloud firestore databases describe
```

Flags: `--database`

### `list`

Lists all Firestore databases under the project.

```bash
gcloud firestore databases list
```

Flags: `--filter`, `--limit`, `--page-size`, `--show-deleted`, `--sort-by`, `--uri`

### `ping`  ⚠️ write

Times the connection and ping time for a Firestore with MongoDB compatibility database.

```bash
gcloud firestore databases ping --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

### `restore`  ⚠️ write

Restores a Cloud Firestore database from a backup.

```bash
gcloud firestore databases restore --destination-database --source-backup
```

- `--destination-database`: Destination database to restore to. Destination database will be created in…
- `--source-backup`: The source backup to restore from. For example, to restore from backup…

Flags: `--encryption-type`, `--kms-key-name`, `--tags`

### `update`  ⚠️ write

Update the database configuration of a Cloud Firestore database.

```bash
gcloud firestore databases update
gcloud firestore databases update --type=firestore-native
```

- `--type`: The database type. _TYPE_ must be one of: *datastore-mode*, *firestore-native*.

Flags: `--async`, `--concurrency-mode`, `--database`, `--delete-protection`, `--enable-firestore-data-access`, `--enable-mongodb-compatible-data-access`, `--enable-pitr`, `--enable-realtime-updates`
