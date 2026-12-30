# `gcloud datalineage processes`

Manage Data Lineage processes. Back to [index](index.md).

### `create`  ⚠️ write

Create a Data Lineage process.

```bash
gcloud datalineage processes create PROCESS
gcloud datalineage processes create my-process --location=us-central1 --display-name="My Process" --origin-source-type=custom --origin-name="my-app"
```

- `--location`: The location of the process. To set the `location` attribute: * provide the…
- `--display-name`: A human-readable name for the process.
- `--origin-source-type`: Type of the source. Use of a source type other than `custom` for process…
- `--origin-name`: The name of the origin (e.g. the application or pipeline name).

Flags: `--attributes`

### `delete`  ⚠️ write

Delete a Data Lineage process.

```bash
gcloud datalineage processes delete PROCESS
gcloud datalineage processes delete my-process --location=us-central1
```

- `--location`: The location of the process. To set the `location` attribute: * provide the…

Flags: `--async`

### `describe`

Describe a Data Lineage process.

```bash
gcloud datalineage processes describe PROCESS
gcloud datalineage processes describe my-process --location=us-central1
```

- `--location`: The location of the process. To set the `location` attribute: * provide the…

### `list`

List Data Lineage processes.

```bash
gcloud datalineage processes list --location
gcloud datalineage processes list --location=us
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a data lineage process.

```bash
gcloud datalineage processes update PROCESS
gcloud datalineage processes update my-process --location=us-central1 --display-name="New Name"
```

- `--location`: The location of the process. To set the `location` attribute: * provide the…
- `--display-name`: The new display name of the process.

Flags: `--attributes`
