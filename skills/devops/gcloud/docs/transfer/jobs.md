# `gcloud transfer jobs`

Manage transfer jobs. Back to [index](index.md).

### `create`  ⚠️ write

Create a Transfer Service transfer job.

```bash
gcloud transfer jobs create SOURCE DESTINATION
gcloud transfer jobs create gs://foo gs://bar/baz/
gcloud transfer jobs create s3://foo gs://bar --name=my-test-job --source-creds-file=/examplefolder/creds.txt --schedule-repeats-every=1d
```

- `--name`: A unique identifier for the job. Referring to your source and destination is…
- `--source-creds-file`: Path to a local file on your machine that includes credentials for an Amazon…
- `--schedule-repeats-every`: Set the frequency of the job using the absolute duration format (e.g., 1 month…

Flags: `--custom-storage-class`, `--delete-from`, `--description`, `--destination-agent-pool`, `--do-not-run`, `--enable-posix-transfer-logs`, `--event-stream-expires`, `--event-stream-name`, `--event-stream-starts`, `--exclude-prefixes`, `--include-modified-after-absolute`, `--include-modified-after-relative`, `--include-modified-before-absolute`, `--include-modified-before-relative`, `--include-prefixes`, `--include-storage-classes`, `--intermediate-storage-path`, `--log-action-states`, `--log-actions`, `--manifest-file` (+18 more: `--help`)

### `delete`  ⚠️ write

Delete a Transfer Service transfer job.

```bash
gcloud transfer jobs delete NAME
gcloud transfer jobs delete foo
```

### `describe`

Get configuration and latest operation details about transfer job.

```bash
gcloud transfer jobs describe NAME
gcloud transfer jobs describe JOB-NAME
gcloud transfer jobs describe JOB-NAME --format="json(latestOperationName)"
```

### `list`

List Transfer Service transfer jobs.

```bash
gcloud transfer jobs list
gcloud transfer jobs list
gcloud transfer jobs list --job-statuses=disabled
```

- `--job-statuses`: List only jobs with the statuses you specify. Options include 'enabled',…

Flags: `--expand-table`, `--job-names`, `--job-type`, `--limit`, `--page-size`

### `monitor`  ⚠️ write

Track progress in real time for a transfer job's latest operation.

```bash
gcloud transfer jobs monitor NAME
gcloud transfer jobs monitor JOB-NAME
gcloud transfer jobs monitor JOB-NAME
```

### `run`  ⚠️ write

Run a Transfer Service transfer job.

```bash
gcloud transfer jobs run NAME
gcloud transfer jobs run foo
```

Flags:  (+1 more: `--help`)

### `update`  ⚠️ write

Update a Transfer Service transfer job.

```bash
gcloud transfer jobs update NAME
gcloud transfer jobs update foo --status=disabled
gcloud transfer jobs update foo --clear-schedule
```

- `--status`: Specify this flag to change the status of the job. Options include 'enabled',…
- `--clear-schedule`: Remove the job's entire schedule by clearing all scheduling flags. The job…

Flags: `--custom-storage-class`, `--delete-from`, `--description`, `--destination`, `--destination-agent-pool`, `--enable-posix-transfer-logs`, `--event-stream-expires`, `--event-stream-name`, `--event-stream-starts`, `--exclude-prefixes`, `--include-modified-after-absolute`, `--include-modified-after-relative`, `--include-modified-before-absolute`, `--include-modified-before-relative`, `--include-prefixes`, `--include-storage-classes`, `--intermediate-storage-path`, `--log-action-states`, `--log-actions`, `--manifest-file` (+47 more: `--help`)
