# `gcloud colab schedules`

Manage Colab Enterprise notebook execution schedules. Back to [index](index.md).

### `create`  ⚠️ write

Create a schedule.

```bash
gcloud colab schedules create --execution-display-name --gcs-output-uri --notebook-runtime-template (--service-account \| --user-email) --cron-schedule --display-name
gcloud colab schedules create --region=us-central1 --display-name=my-schedule --cron-schedule='TZ=America/Los_Angeles * * * * *' --max-concurrent-runs=1 --start-time=2025-01-01T00:00:00-06:00 --execution-display-name=my-execution --notebook-runtime-template=my-runtime-template-id --gcs-notebook-uri=gs://my-bucket/my-notebook.ipynb --service-account=my-service-account@my-project.iam.gserviceaccount.com --gcs-output-uri=gs://my-bucket/results
```

- `--user-email`: The user email to run the execution as. This requires the provided runtime…
- `--display-name`: The display name of the schedule.
- `--cron-schedule`: Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs.…
- `--execution-display-name`: The display name of the execution.
- `--notebook-runtime-template`: ID of the notebook runtime template or fully qualified identifier for the…

Flags: `--commit-sha`, `--dataform-repository-name`, `--enable-queueing`, `--end-time`, `--execution-timeout`, `--gcs-notebook-uri`, `--gcs-output-uri`, `--generation`, `--max-concurrent-runs`, `--max-runs`, `--region`, `--service-account`, `--start-time`

### `delete`  ⚠️ write

Delete a schedule.

```bash
gcloud colab schedules delete SCHEDULE
gcloud colab schedules delete my-schedule --region=us-central1
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…

Flags: `--async`

### `describe`

Describe a schedule.

```bash
gcloud colab schedules describe SCHEDULE
gcloud colab schedules describe my-schedule --region=us-central1
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…

### `list`

List your Colab Enterprise notebook execution schedules.

```bash
gcloud colab schedules list
gcloud colab schedules list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `pause`  ⚠️ write

Pause a schedule.

```bash
gcloud colab schedules pause SCHEDULE
gcloud colab schedules pause my-schedule --region=us-central1
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…

### `resume`  ⚠️ write

Resume a schedule.

```bash
gcloud colab schedules resume SCHEDULE
gcloud colab schedules resume my-schedule --region=us-central1
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…

Flags: `--enable-catch-up`

### `update`  ⚠️ write

Update a schedule.

```bash
gcloud colab schedules update SCHEDULE
gcloud colab schedules update my-schedule --region=us-central1 --cron-schedule='TZ=America/Los_Angeles 0 0 * * 0' --max-runs=2
```

- `--region`: Cloud region for the schedule. To set the `region` attribute: * provide the…
- `--cron-schedule`: Cron schedule (https://en.wikipedia.org/wiki/Cron) to launch scheduled runs.…
- `--max-runs`: The max runs for the schedule.

Flags: `--display-name`, `--enable-queueing`, `--end-time`, `--max-concurrent-runs`, `--start-time`
