# `gcloud datalineage lineage-events`

Manage Data Lineage events. Back to [index](index.md).

### `create`  ⚠️ write

Create a Data Lineage event.

```bash
gcloud datalineage lineage-events create LINEAGE_EVENT --start-time
gcloud datalineage lineage-events create my-event --run=my-run --process=my-process --location=us-central1 --start-time="2026-06-19T10:00:00Z" --end-time="2026-06-19T10:30:00Z"
gcloud datalineage lineage-events create my-event --run=my-run --process=my-process --location=us-central1 --start-time="2026-06-19T10:00:00Z" --links="source={fullyQualifiedName=my_source_fqn,field=[col1]},target={fullyQualifiedName=my_target_fqn,field=[col2]}"
```

- `--start-time`: The start time of the lineage event.
- `--location`: The location of the lineage_event. To set the `location` attribute: * provide…
- `--run`: The name of the run. To set the `run` attribute: * provide the argument…
- `--process`: The name of the process. To set the `process` attribute: * provide the…
- `--end-time`: The end time of the lineage event.

Flags: `--links`

### `delete`  ⚠️ write

Delete a Data Lineage event.

```bash
gcloud datalineage lineage-events delete LINEAGE_EVENT
gcloud datalineage lineage-events delete my-event --run=my-run --process=my-process --location=us-central1
```

- `--location`: The location of the lineage_event. To set the `location` attribute: * provide…
- `--run`: The name of the run. To set the `run` attribute: * provide the argument…
- `--process`: The name of the process. To set the `process` attribute: * provide the…

### `describe`

Describe a Data Lineage event.

```bash
gcloud datalineage lineage-events describe LINEAGE_EVENT
gcloud datalineage lineage-events describe my-event --run=my-run --process=my-process --location=us-central1
```

- `--location`: The location of the lineage_event. To set the `location` attribute: * provide…
- `--run`: The name of the run. To set the `run` attribute: * provide the argument…
- `--process`: The name of the process. To set the `process` attribute: * provide the…

### `list`

List Data Lineage events.

```bash
gcloud datalineage lineage-events list --run
gcloud datalineage lineage-events list --run=my-run --process=my-process --location=us-central1
```

- `--run`: ID of the run or fully qualified identifier for the run. To set the `run`…
- `--location`: The location of the run. To set the `location` attribute: * provide the…
- `--process`: The name of the process. To set the `process` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
