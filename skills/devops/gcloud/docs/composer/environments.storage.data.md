# `gcloud composer environments storage data`

Manage data for Cloud Composer environments. Back to [index](index.md).

### `delete`  ⚠️ write

Delete data from an Cloud Composer environment's Cloud Storage bucket.

```bash
gcloud composer environments storage data delete [TARGET] --environment
gcloud composer environments storage data delete path/to/data --environment=environment-1 --location=us-east1
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--location`: Region where Composer environment runs or in which to create the environment.…

### `export`

Export data from an environment into local storage or Cloud Storage.

```bash
gcloud composer environments storage data export --destination --environment
```

- `--destination`: The path to an existing local directory or a Cloud Storage bucket/directory…
- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--location`: Region where Composer environment runs or in which to create the environment.…

Flags: `--source`

### `import`  ⚠️ write

Import data from local storage or Cloud Storage into an environment.

```bash
gcloud composer environments storage data import --environment --source
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--source`: Path to a local directory/file or Cloud Storage bucket/object to be imported…
- `--location`: Region where Composer environment runs or in which to create the environment.…

Flags: `--destination`

### `list`

List the data for a Cloud Composer environment.

```bash
gcloud composer environments storage data list --environment
gcloud composer environments storage data list --environment=environment-1 --location=us-central1
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--location`: Region where Composer environment runs or in which to create the environment.…
