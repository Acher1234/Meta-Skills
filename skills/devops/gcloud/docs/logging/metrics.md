# `gcloud logging metrics`

Manages logs-based metrics. Back to [index](index.md).

### `create`  ⚠️ write

Create a logs-based metric.

```bash
gcloud logging metrics create METRIC_NAME (--config-from-file)
gcloud logging metrics create high_severity_count --description="Number of high severity log entries" --log-filter="severity > WARNING"
gcloud logging metrics create my_metric --config-from-file=$PATH_TO_FILE
```

- `--config-from-file`: A path to a YAML or JSON file specifying the logs-based metric to create. For…
- `--description`: The metric's description.
- `--log-filter`: The metric's filter expression.

Flags: `--bucket-name`

### `delete`  ⚠️ write

Delete a logs-based metric.

```bash
gcloud logging metrics delete METRIC_NAME
gcloud logging metrics delete high_severity_count
```

### `describe`

Display the definition of a logs-based metric.

```bash
gcloud logging metrics describe METRIC_NAME
gcloud logging metrics describe high_severity_count
```

### `list`

Display all logs-based metrics.

```bash
gcloud logging metrics list
gcloud logging metrics list --limit=10
```

- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--sort-by`

### `update`  ⚠️ write

Update the definition of a logs-based metric.

```bash
gcloud logging metrics update METRIC_NAME (--config-from-file)
gcloud logging metrics update high_severity_count --description="Count of high-severity log entries."
gcloud logging metrics update high_severity_count --log-filter="severity >= WARNING"
```

- `--config-from-file`: A path to a YAML file specifying the updates to be made to the logs-based…
- `--description`: A new description for the metric. If omitted, the description is not changed.
- `--log-filter`: A new filter string for the metric. If omitted, the filter is not changed.

Flags: `--bucket-name`
