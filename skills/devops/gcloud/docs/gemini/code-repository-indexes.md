# `gcloud gemini code-repository-indexes`

Manage Code Repository Index resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a code repository index instance.

```bash
gcloud gemini code-repository-indexes create CODE_REPOSITORY_INDEX
gcloud gemini code-repository-indexes create my-instance --project=my-project --location=us-central1
gcloud gemini code-repository-indexes create my-instance --project=my-project --location=us-central1
```

- `--location`: The location id of the codeRepositoryIndex resource. To set the `location`…

Flags: `--async`, `--kms-key`, `--labels`, `--request-id`

### `delete`  ⚠️ write

Delete a code repository index instance.

```bash
gcloud gemini code-repository-indexes delete CODE_REPOSITORY_INDEX
gcloud gemini code-repository-indexes delete my-instance --project=my-project --location=us-central1
```

- `--location`: The location id of the codeRepositoryIndex resource. To set the `location`…

Flags: `--async`, `--force`, `--request-id`

### `describe`

Get details of a code repository index instance.

```bash
gcloud gemini code-repository-indexes describe CODE_REPOSITORY_INDEX
gcloud gemini code-repository-indexes describe my-instance --project=my-project --location=us-central1
```

- `--location`: The location id of the codeRepositoryIndex resource. To set the `location`…

### `list`

List all code repository index instances in a specified project and location.

```bash
gcloud gemini code-repository-indexes list --location
gcloud gemini code-repository-indexes list --project=my-project --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the configuration of a code repository index instance.

```bash
gcloud gemini code-repository-indexes update CODE_REPOSITORY_INDEX
gcloud gemini code-repository-indexes update `my-instance` --project=my-project --location=us-central1 --labels='{"my_label": "my_value"}'
```

- `--location`: The location id of the codeRepositoryIndex resource. To set the `location`…
- `--labels`: Set labels to new value. Labels as key value pairs. *KEY*::: Keys must start…

Flags: `--async`, `--request-id` (+3 more: `--help`)
