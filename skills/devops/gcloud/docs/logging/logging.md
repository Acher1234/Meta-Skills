# `gcloud logging`

Manage Cloud Logging. Back to [index](index.md).

### `copy`  ⚠️ write

Copy log entries.

```bash
gcloud logging copy BUCKET_ID DESTINATION --location
gcloud logging copy BUCKET_ID DESTINATION --location=LOCATION
gcloud logging copy BUCKET_ID DESTINATION --location=LOCATION --log-filter='timestamp<="2021-05-31T23:59:59Z" AND timestamp>="2021-05-31T00:00:00Z"'
```

- `--location`: Location of the log bucket.
- `--log-filter`: A filter specifying which log entries to copy. The filter must be no more than…

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `read`

Read log entries.

```bash
gcloud logging read [LOG_FILTER]
gcloud logging read "resource.type=gce_instance"
gcloud logging read "severity>=ERROR"
```

- `--location`: Location of the log bucket. If this argument is provided then `--bucket` and…

Flags: `--billing-account`, `--bucket`, `--folder`, `--freshness`, `--limit`, `--order`, `--organization`, `--project`, `--resource-names`, `--view`

### `write`  ⚠️ write

Write a log entry.

```bash
gcloud logging write LOG_NAME MESSAGE
gcloud logging write LOG_NAME "A simple entry"
gcloud logging write LOG_NAME "Urgent message" --severity=ALERT
```

- `--severity`: Severity level of the log entry. _SEVERITY_ must be one of: *DEFAULT*,…

Flags: `--billing-account`, `--folder`, `--monitored-resource-labels`, `--monitored-resource-type`, `--organization`, `--payload-type`, `--project`
