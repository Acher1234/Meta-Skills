# `gcloud dataplex datascans jobs`

Manage Dataplex Datascan Jobs service. Back to [index](index.md).

### `describe`

Describe a Dataplex datascan job.

```bash
gcloud dataplex datascans jobs describe JOB
gcloud dataplex datascans jobs describe test-job --location=us-central1 --datascan=test-datascan
gcloud dataplex datascans jobs describe test-job --location=us-central1 --datascan=test-datascan --view=FULL
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…
- `--datascan`: Datascan ID of the Dataplex datascan resource. To set the `datascan`…
- `--view`: Displays spec and result data based on the argument value. The default view is…

### `list`

List job runs of a Dataplex datascan resource.

```bash
gcloud dataplex datascans jobs list --datascan
```

- `--datascan`: ID of the datascan or fully qualified identifier for the datascan. To set the…
- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
