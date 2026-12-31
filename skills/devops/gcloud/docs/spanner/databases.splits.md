# `gcloud spanner databases splits`

Manage the split points for Spanner databases. Back to [index](index.md).

### `add`  ⚠️ write

Add split points to a Spanner database.

```bash
gcloud spanner databases splits add DATABASE --splits-file
gcloud spanner databases splits add my-database-id --instance=my-instance-id --splits-file=path/to/splits.txt --initiator=my-initiator-string --split-expiration-date=2024-08-15T15:55:10Z
```

- `--splits-file`: The path of a file containing split points to add to the database. Separate…
- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…
- `--initiator`: The tag to identify the initiator of the split points.
- `--split-expiration-date`: The date when the split points become system managed and becomes eligible for…

### `list`

List split points that are added by a user to a Spanner database.

```bash
gcloud spanner databases splits list DATABASE
gcloud spanner databases splits list my-database-id --instance=my-instance-id
```

- `--instance`: The Cloud Spanner instance for the database. To set the `instance` attribute:…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`
