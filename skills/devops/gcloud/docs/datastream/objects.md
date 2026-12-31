# `gcloud datastream objects`

Manage Datastream stream objects. Back to [index](index.md).

### `describe`

Show details about a Stream object.

```bash
gcloud datastream objects describe OBJECT
gcloud datastream objects describe my-object --stream=my-stream --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…
- `--stream`: The stream name. To set the `stream` attribute: * provide the argument…

Flags: `--endpoint-mode`

### `list`

List a Datastream stream objects.

```bash
gcloud datastream objects list --stream
```

- `--stream`: ID of the stream or fully qualified identifier for the stream. To set the…
- `--location`: The Cloud location for the stream. To set the `location` attribute: * provide…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `lookup`

Lookup a Datastream stream object.

```bash
gcloud datastream objects lookup --stream
gcloud datastream objects lookup --stream=my-stream --location=us-central1 --mysql-database=my-db --mysql-table=my-table
gcloud datastream objects lookup --stream=my-stream --location=us-central1 --oracle-schema=my-schema --oracle-table=my-table
```

- `--stream`: ID of the stream or fully qualified identifier for the stream. To set the…
- `--location`: The Cloud location for the stream. To set the `location` attribute: * provide…
- `--mysql-database`: Mysql database for the object.
- `--mysql-table`: Mysql table for the object.
- `--oracle-schema`: Oracle schema for the object.

Flags: `--endpoint-mode`, `--oracle-table`, `--postgresql-schema`, `--postgresql-table`, `--salesforce-object-name`, `--spanner-schema`, `--spanner-table`, `--sqlserver-schema`, `--sqlserver-table`

### `start-backfill`  ⚠️ write

Start a backfill job for a Stream object.

```bash
gcloud datastream objects start-backfill OBJECT
gcloud datastream objects start-backfill my-object --stream=my-stream --location=us-central1
gcloud datastream objects start-backfill my-object --stream=my-stream --location=us-central1 --sql-where-clause="t.key1 = 'value1'"
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…
- `--stream`: The stream name. To set the `stream` attribute: * provide the argument…
- `--sql-where-clause`: A SQL-query WHERE clause selecting which data should be included, not…

Flags: `--endpoint-mode`

### `stop-backfill`  ⚠️ write

Stop a backfill job for a Stream object.

```bash
gcloud datastream objects stop-backfill OBJECT
gcloud datastream objects stop-backfill my-object --stream=my-stream --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…
- `--stream`: The stream name. To set the `stream` attribute: * provide the argument…

Flags: `--endpoint-mode`
