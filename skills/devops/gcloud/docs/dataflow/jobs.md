# `gcloud dataflow jobs`

A group of subcommands for working with Dataflow jobs. Back to [index](index.md).

### `archive`  ⚠️ write

Archives a job.

```bash
gcloud dataflow jobs archive JOB_ID
```

- `--region`: Region ID of the job's regional endpoint. Defaults to 'us-central1'.

### `cancel`  ⚠️ write

Cancels all jobs that match the command line arguments.

```bash
gcloud dataflow jobs cancel JOB_ID …
```

- `--region`: Region ID of the jobs' regional endpoint. Defaults to 'us-central1'.

Flags: `--force`

### `describe`

Outputs the Job object resulting from the Get API.

```bash
gcloud dataflow jobs describe JOB_ID
```

- `--region`: Region ID of the job's regional endpoint. Defaults to 'us-central1'.

Flags: `--full`

### `drain`  ⚠️ write

Drains all jobs that match the command line arguments.

```bash
gcloud dataflow jobs drain JOB_ID …
```

- `--region`: Region ID of the jobs' regional endpoint. Defaults to 'us-central1'.

### `list`

Lists all jobs in a particular project, optionally filtered by region.

```bash
gcloud dataflow jobs list
```

- `--region`: Only resources from the given region are queried. If not provided, an attempt…

Flags: `--created-after`, `--created-before`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--status`, `--uri`

### `pause`  ⚠️ write

Starts pausing all given jobs.

```bash
gcloud dataflow jobs pause JOB_ID …
```

- `--region`: Region ID of the jobs' regional endpoint. Defaults to 'us-central1'.

### `resume`  ⚠️ write

Starts resuming all given jobs.

```bash
gcloud dataflow jobs resume JOB_ID …
```

- `--region`: Region ID of the jobs' regional endpoint. Defaults to 'us-central1'.

### `run`  ⚠️ write

Runs a job from the specified path.

```bash
gcloud dataflow jobs run JOB_NAME --gcs-location
```

- `--gcs-location`: The Google Cloud Storage location of the job template to run. (Must be a URL…
- `--region`: Region ID of the job's regional endpoint. Defaults to 'us-central1'.
- `--zone`: (DEPRECATED) The zone to run the workers in. The --zone option is deprecated;…

Flags: `--additional-experiments`, `--additional-pipeline-options`, `--additional-user-labels`, `--dataflow-kms-key`, `--disable-public-ips`, `--enable-streaming-engine`, `--enable-turnkey-alerts`, `--max-workers`, `--network`, `--num-workers`, `--parameters`, `--service-account-email`, `--staging-location`, `--subnetwork`, `--transform-name-mappings`, `--update`, `--worker-machine-type`, `--worker-region`, `--worker-zone`

### `show`

Shows a short description of the given job.

```bash
gcloud dataflow jobs show JOB_ID
```

- `--region`: Region ID of the job's regional endpoint. Defaults to 'us-central1'.

Flags: `--environment`, `--steps`

### `update-options`  ⚠️ write

Update pipeline options on-the-fly for running Dataflow jobs.

```bash
gcloud dataflow jobs update-options JOB_ID
```

- `--region`: Region ID of the job's regional endpoint. Defaults to 'us-central1'.

Flags: `--autoscaling-max-num-workers`, `--autoscaling-max-workers`, `--autoscaling-min-num-workers`, `--autoscaling-min-workers`, `--autoscaling-schedule`, `--autoscaling-schedule-duration-seconds`, `--autoscaling-schedule-priority`, `--autoscaling-schedule-timezone`, `--autoscaling-worker-utilization-hint`, `--max-num-workers`, `--min-num-workers`, `--set-schedule`, `--unset-schedule`, `--unset-schedules`, `--unset-worker-utilization-hint`, `--worker-utilization-hint`
