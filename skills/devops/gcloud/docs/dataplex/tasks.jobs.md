# `gcloud dataplex tasks jobs`

Manage Dataplex Jobs services. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Dataplex Job running a particular task.

```bash
gcloud dataplex tasks jobs cancel JOB
gcloud dataplex tasks jobs cancel test-job --location=us-central1 --lake=test-lake --task=test-task
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…
- `--task`: Identifier of the Dataplex task resource. To set the `task` attribute: *…

### `describe`

Describe a Dataplex job running a particular task.

```bash
gcloud dataplex tasks jobs describe JOB
gcloud dataplex tasks jobs describe test-job --location=us-central1 --lake=test-lake --task=test-task
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--lake`: Identifier of the Dataplex lake resource. To set the `lake` attribute: *…
- `--task`: Identifier of the Dataplex task resource. To set the `task` attribute: *…

### `list`

List job runs of a Dataplex task resource.

```bash
gcloud dataplex tasks jobs list --task
```

- `--task`: ID of the task or fully qualified identifier for the task. To set the `task`…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--lake`, `--limit`, `--page-size`, `--sort-by`, `--uri`
