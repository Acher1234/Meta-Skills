# `gcloud metastore services`

Manage Dataproc Metastore services. Back to [services](../services.md).

### `alter-table-properties`  ⚠️ write

Alter metadata table properties.

```bash
gcloud metastore services alter-table-properties SERVICE --properties --table-name --update-mask
gcloud metastore services alter-table-properties my-metastore-service --location=us-central1 --table-name=databases/my-database/tables/my-table --update-mask=properties.a,properties.b --properties=a=1,b=2
```

- `--table-name`: The name of the table containing the properties you're altering in the…
- `--update-mask`: A string where field names are separated by a comma. Specifies the metadata…
- `--properties`: A string where field names are separated by a comma. Describes the desired…
- `--location`: The location of the Dataproc Metastore service. If not specified, will use…

Flags: `--async`
