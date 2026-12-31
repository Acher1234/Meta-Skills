# `gcloud logging scopes`

Manages Cloud Logging log scopes. Back to [index](index.md).

### `create`  ⚠️ write

Create a log scope.

```bash
gcloud logging scopes create LOG_SCOPE_ID --resource-names
```

- `--resource-names`: Comma-separated list of resource names in this log scope. It could be one or…

Flags: `--description`, `--folder`, `--organization`, `--project`

### `delete`  ⚠️ write

Delete a log scope.

```bash
gcloud logging scopes delete LOG_SCOPE_ID
```

Flags: `--folder`, `--organization`, `--project`

### `describe`

Display information about a log scope.

```bash
gcloud logging scopes describe LOG_SCOPE_ID
gcloud logging scopes describe my-scope --project=my-project
```

- `--project`: Project of the log scope to describe. The Google Cloud project ID to use for…

Flags: `--folder`, `--organization`

### `list`

List the defined log scopes.

```bash
gcloud logging scopes list
gcloud logging scopes list --project=my-project
```

- `--project`: Project of the log scopes to list. The Google Cloud project ID to use for this…

Flags: `--filter`, `--folder`, `--limit`, `--organization`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a log scope.

```bash
gcloud logging scopes update LOG_SCOPE_ID
gcloud logging scopes update my-scope --description=my-new-description --project=my-project
gcloud logging scopes update my-scope --resource-names=projects/my-project,projects/another-project --project=my-project
```

- `--description`: A new description for the log scope.
- `--resource-names`: A new set of resource names for the log scope.
