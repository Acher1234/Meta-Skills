# `gcloud metastore services migrations`

Manage the migration to a Dataproc Metastore service. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a migration.

```bash
gcloud metastore services migrations delete MIGRATION
gcloud metastore services migrations delete my-migration --service=my-service
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--service`: The identifier of the Dataproc Metastore service To set the `service`…

Flags: `--async`

### `describe`

Describe a migration.

```bash
gcloud metastore services migrations describe MIGRATION
gcloud metastore services migrations describe my-migration --service=my-service
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--service`: The identifier of the Dataproc Metastore service To set the `service`…

### `list`

List migrations for a Dataproc Metastore service.

```bash
gcloud metastore services migrations list --service
gcloud metastore services migrations list --service=my-service
```

- `--service`: ID of the service or fully qualified identifier for the service. To set the…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `start`  ⚠️ write

Start the migration from a Dataproc Metastore service to Lakehouse runtime catalog(s).

```bash
gcloud metastore services migrations start SERVICE
gcloud metastore services migrations start my-service --location=us-central1 --mode=backfill --hive-catalog=projects/my-project/catalogs/my-hive-catalog
gcloud metastore services migrations start my-service --location=us-central1 --mode=backfill --hive-catalog=projects/my-project/catalogs/my-hive-catalog --hive-databases=db1,db2 --iceberg-catalog=projects/my-project/catalogs/my-iceberg-catalog --iceberg-namespaces=ns1,ns2
```

- `--location`: The location of the Dataproc Metastore service. If not specified, will use…
- `--mode`: Execution mode of the migration. _MODE_ must be (only one value is supported):…
- `--hive-catalog`: Target catalog for migrated databases and tables. Format:…
- `--hive-databases`: Comma-separated list of databases to migrate to the Hive catalog. Defaults to…
- `--iceberg-catalog`: Target catalog for migrated Iceberg metadata. Format:…

Flags: `--async`, `--conflict-policy`, `--dry-run`, `--iceberg-namespaces`, `--migration-execution-id`, `--report-path`
