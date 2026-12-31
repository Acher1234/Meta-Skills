# `gcloud ai-platform versions`

AI Platform Versions commands. Back to [index](index.md).

### `create`  ⚠️ write

Create a new AI Platform version.

```bash
gcloud ai-platform versions create VERSION --model
gcloud ai-platform versions create versionId --model=model-name
```

- `--model`: Name of the model.
- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

Flags: `--accelerator`, `--async`, `--config`, `--description`, `--framework`, `--labels`, `--machine-type`, `--max-nodes`, `--metric-targets`, `--min-nodes`, `--origin`, `--python-version`, `--runtime-version`, `--staging-bucket`

### `delete`  ⚠️ write

Delete an existing AI Platform version.

```bash
gcloud ai-platform versions delete VERSION --model
```

- `--model`: Name of the model.
- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

### `describe`

Describe an existing AI Platform version.

```bash
gcloud ai-platform versions describe VERSION --model
```

- `--model`: Name of the model.
- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

### `list`

List existing AI Platform versions.

```bash
gcloud ai-platform versions list --model
```

- `--model`: Name of the model.
- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-default`

Sets an existing AI Platform version as the default for its model.

```bash
gcloud ai-platform versions set-default VERSION --model
```

- `--model`: Name of the model.
- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

### `update`  ⚠️ write

Update an AI Platform version.

```bash
gcloud ai-platform versions update VERSION
```

- `--region`: Google Cloud region of the regional endpoint to use for this command. For the…

Flags: `--config`, `--description`, `--model` (+3 more: `--help`)
