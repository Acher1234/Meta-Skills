# `gcloud dataplex datascans`

Manage Dataplex Datascan. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a Dataplex Datascan resource.

```bash
gcloud dataplex datascans delete DATASCAN
gcloud dataplex datascans delete test-datascan --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--async`

### `describe`

Describe a Dataplex datascan resource.

```bash
gcloud dataplex datascans describe DATASCAN
gcloud dataplex datascans describe test-datascan --project=test-project --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--view`

### `get-iam-policy`

Get the IAM policy for a Dataplex datascan resource.

```bash
gcloud dataplex datascans get-iam-policy DATASCAN
gcloud dataplex datascans get-iam-policy test-datascan --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Dataplex Datascan resources under a project.

```bash
gcloud dataplex datascans list
gcloud dataplex datascans list --project=test-project --location=us-central1
gcloud dataplex datascans list --project=test-project --location=-
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `run`  ⚠️ write

Run a Dataplex DataScan resource.

```bash
gcloud dataplex datascans run DATASCAN
gcloud dataplex datascans run test-datascan --location=us-central1
```

- `--location`: Location of the Dataplex resource. To set the `location` attribute: * provide…

### `set-iam-policy`  ⚠️ write

Set the IAM policy to a Dataplex datascan as defined in a JSON or YAML file.

```bash
gcloud dataplex datascans set-iam-policy DATASCAN POLICY_FILE
gcloud dataplex datascans set-iam-policy --location=us-central1 test-datascan policy.json
```

- `--location`: The location of the Dataplex resource. To set the `location` attribute: *…
