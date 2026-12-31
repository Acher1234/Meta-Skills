# `gcloud logging sinks`

Manages sinks used to route logs to storage or export destinations. Back to [index](index.md).

### `create`  ⚠️ write

Create a log sink.

```bash
gcloud logging sinks create SINK_NAME DESTINATION
```

Flags: `--billing-account`, `--custom-writer-identity`, `--description`, `--disabled`, `--exclusion`, `--folder`, `--include-children`, `--intercept-children`, `--log-filter`, `--organization`, `--project`, `--use-partitioned-tables`

### `delete`  ⚠️ write

Delete a sink.

```bash
gcloud logging sinks delete SINK_NAME
```

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `describe`

Display information about a sink.

```bash
gcloud logging sinks describe SINK_NAME
```

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `list`

List the defined sinks.

```bash
gcloud logging sinks list
```

Flags: `--billing-account`, `--filter`, `--folder`, `--limit`, `--organization`, `--project`, `--sink-filter`, `--sort-by`

### `update`  ⚠️ write

Update a sink.

```bash
gcloud logging sinks update SINK_NAME [DESTINATION]
```

Flags: `--billing-account`, `--custom-writer-identity`, `--description`, `--disabled`, `--folder`, `--include-children`, `--intercept-children`, `--log-filter`, `--organization`, `--project`, `--use-partitioned-tables` (+4 more: `--help`)
