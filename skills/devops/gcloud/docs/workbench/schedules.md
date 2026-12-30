# `gcloud workbench schedules`

Workbench schedules command group. Back to [index](index.md).

### `create`  ⚠️ write

Create a schedule.

```bash
gcloud workbench schedules create --execution-display-name --gcs-output-uri --service-account --cron-schedule --display-name --region
gcloud workbench schedules create --region=us-central1 --display-name=my-schedule --cron-schedule='TZ=America/Los_Angeles * * * * *' --max-concurrent-runs=1 --start-time=2025-01-01T00:00:00-06:00 --execution-display-name=my-execution --gcs-notebook-uri=gs://my-bucket/my-notebook.ipynb --service-account=my-service-account@my-project.iam.gserviceaccount.com --gcs-output-uri=gs://my-bucket/results --machine-type=n1-standard-4
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--display-name`: The display name of the schedule.
- `--cron-schedule`: Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs.…
- `--execution-display-name`: The display name of the execution.
- `--service-account`: The service account to run the execution as

Flags: `--accelerator-count`, `--accelerator-type`, `--disk-size-gb`, `--disk-type`, `--enable-internet-access`, `--enable-queueing`, `--end-time`, `--execution-timeout`, `--gcs-notebook-uri`, `--gcs-output-uri`, `--generation`, `--kernel-name`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--machine-type`, `--max-concurrent-runs`, `--max-runs`, `--network` (+3 more: `--help`)

### `delete`  ⚠️ write

Delete a schedule.

```bash
gcloud workbench schedules delete SCHEDULE
gcloud workbench schedules delete my-schedule --region=us-central1
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…

Flags: `--async`

### `describe`

Describe a schedule.

```bash
gcloud workbench schedules describe SCHEDULE
gcloud workbench schedules describe my-schedule --region=us-central1
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…

### `list`

List your Workbench notebook execution schedules.

```bash
gcloud workbench schedules list --region
gcloud workbench schedules list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `pause`  ⚠️ write

Pause a schedule.

```bash
gcloud workbench schedules pause SCHEDULE
gcloud workbench schedules pause my-schedule --region=us-central1
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…

### `resume`  ⚠️ write

Resume a schedule.

```bash
gcloud workbench schedules resume SCHEDULE
gcloud workbench schedules resume my-schedule --region=us-central1
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…

Flags: `--enable-catch-up`

### `update`  ⚠️ write

Update a schedule.

```bash
gcloud workbench schedules update SCHEDULE
gcloud workbench schedules update my-schedule --region=us-central1 --cron-schedule='TZ=America/Los_Angeles 0 0 * * 0' --max-runs=2
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…
- `--cron-schedule`: Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs.…
- `--max-runs`: The max runs for the schedule.

Flags: `--display-name`, `--enable-queueing`, `--end-time`, `--max-concurrent-runs`, `--start-time`
