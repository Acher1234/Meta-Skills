# `gcloud datalineage runs`

Manage Data Lineage runs. Back to [index](index.md).

### `create`  ⚠️ write

Create a data lineage run.

```bash
gcloud datalineage runs create RUN --start-time --state
gcloud datalineage runs create my-run --process=my-process --location=us-central1 --state=started --start-time="2026-06-19T10:00:00Z"
```

- `--state`: The state of the run. _STATE_ must be one of: *aborted*, *completed*,…
- `--start-time`: The start time of the run.
- `--location`: The location of the run. To set the `location` attribute: * provide the…
- `--process`: The name of the process. To set the `process` attribute: * provide the…

Flags: `--attributes`, `--display-name`, `--end-time`

### `delete`  ⚠️ write

Delete a Data Lineage run.

```bash
gcloud datalineage runs delete RUN
gcloud datalineage runs delete my-run --process=my-process --location=us-central1
```

- `--location`: The location of the run. To set the `location` attribute: * provide the…
- `--process`: The name of the process. To set the `process` attribute: * provide the…

Flags: `--async`

### `describe`

Describe a Data Lineage run.

```bash
gcloud datalineage runs describe RUN
gcloud datalineage runs describe my-run --process=my-process --location=us-central1
```

- `--location`: The location of the run. To set the `location` attribute: * provide the…
- `--process`: The name of the process. To set the `process` attribute: * provide the…

### `list`

List Data Lineage runs.

```bash
gcloud datalineage runs list --process
gcloud datalineage runs list --process=my-process --location=us-central1
```

- `--process`: ID of the process or fully qualified identifier for the process. To set the…
- `--location`: The location of the process. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a data lineage run.

```bash
gcloud datalineage runs update RUN
gcloud datalineage runs update my-run --process=my-process --location=us-central1 --display-name="New Name" --state=completed
```

- `--location`: The location of the run. To set the `location` attribute: * provide the…
- `--process`: The name of the process. To set the `process` attribute: * provide the…
- `--display-name`: The new display name of the run.
- `--state`: The new state of the run. _STATE_ must be one of: *aborted*, *completed*,…

Flags: `--attributes`, `--end-time`
