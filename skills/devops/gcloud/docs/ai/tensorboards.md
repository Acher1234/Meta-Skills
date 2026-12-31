# `gcloud ai tensorboards`

Manage Vertex AI Tensorboards. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Vertex AI Tensorboard.

```bash
gcloud ai tensorboards create --display-name
gcloud ai tensorboards create --display-name="my tensorboard"
gcloud ai tensorboards create --description="my description"
```

- `--display-name`: Display name of the tensorboard.
- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--description`: Description of the tensorboard.

Flags: `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`

### `delete`  ⚠️ write

Delete an existing Vertex AI Tensorboard.

```bash
gcloud ai tensorboards delete TENSORBOARD
gcloud ai tensorboards delete projects/my-project/locations/us-central1/tensorboards/12345
gcloud ai tensorboards delete 12345
```

- `--region`: Cloud region for the tensorboard. To set the `region` attribute: * provide the…

### `describe`

Gets detailed Tensorboard information about the given Tensorboard id.

```bash
gcloud ai tensorboards describe TENSORBOARD
gcloud ai tensorboards describe projects/my-project/locations/us-central1/tensorboards/12345
gcloud ai tensorboards describe 12345
```

- `--region`: Cloud region for the tensorboard. To set the `region` attribute: * provide the…

### `list`

Lists the Tensorboards of the given project and region.

```bash
gcloud ai tensorboards list
gcloud ai tensorboards list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an existing Vertex AI Tensorboard.

```bash
gcloud ai tensorboards update TENSORBOARD
gcloud ai tensorboards update projects/my-project/locations/us-central1/tensorboards/12345 --display-name="updated display name"
```

- `--region`: Cloud region for the tensorboard. To set the `region` attribute: * provide the…
- `--display-name`: Display name of the tensorboard.

Flags: `--description` (+3 more: `--help`)
