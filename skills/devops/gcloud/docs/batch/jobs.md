# `gcloud batch jobs`

Manage Batch job resources. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a job.

```bash
gcloud batch jobs cancel JOB
```

- `--location`: Google Cloud location for the job. To set the `location` attribute: * provide…

### `delete`  ⚠️ write

Delete a job.

```bash
gcloud batch jobs delete JOB
```

- `--location`: Google Cloud location for the job. To set the `location` attribute: * provide…

### `describe`

Show details of a job.

```bash
gcloud batch jobs describe JOB
```

- `--location`: Google Cloud location for the job. To set the `location` attribute: * provide…

### `list`

List jobs for a specified Batch project/location.

```bash
gcloud batch jobs list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `submit`  ⚠️ write

Submit a Batch job.

```bash
gcloud batch jobs submit [JOB]
```

- `--location`: Google Cloud location for the job. To set the `location` attribute: * provide…

Flags: `--config`, `--container-commands-file`, `--container-entrypoint`, `--container-image-uri`, `--job-prefix`, `--machine-type`, `--network`, `--priority`, `--provisioning-model`, `--script-file-path`, `--script-text`, `--subnetwork` (+1 more: `--help`)
