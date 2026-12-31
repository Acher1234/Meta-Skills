# `gcloud composer environments user-workloads-secrets`

Create and manage user workloads Secrets of environment. Back to [index](index.md).

### `create`  ⚠️ write

Create a user workloads Secret.

```bash
gcloud composer environments user-workloads-secrets create --environment --secret-file-path
gcloud composer environments user-workloads-secrets create --environment=env-1 --secret-file-path=secret.yaml
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--secret-file-path`: Path to a local file with a single Kubernetes Secret in YAML format.
- `--location`: Region where Composer environment runs or in which to create the environment.…

### `delete`  ⚠️ write

Delete a user workloads Secret.

```bash
gcloud composer environments user-workloads-secrets delete [SECRET_NAME] --environment
gcloud composer environments user-workloads-secrets delete secret-1 --environment=env-1
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--location`: Region where Composer environment runs or in which to create the environment.…

### `describe`

Get details about a user workloads Secret.

```bash
gcloud composer environments user-workloads-secrets describe [SECRET_NAME] --environment
gcloud composer environments user-workloads-secrets describe secret-1 --environment=env-1
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--location`: Region where Composer environment runs or in which to create the environment.…

### `list`

List user workloads Secrets.

```bash
gcloud composer environments user-workloads-secrets list --environment
gcloud composer environments user-workloads-secrets list --environment=env-1
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--location`: Region where Composer environment runs or in which to create the environment.…

### `update`  ⚠️ write

Update a user workloads Secret.

```bash
gcloud composer environments user-workloads-secrets update --environment --secret-file-path
gcloud composer environments user-workloads-secrets update --environment=env-1 --secret-file-path=secret.yaml
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--secret-file-path`: Path to a local file with a single Kubernetes Secret in YAML format.
- `--location`: Region where Composer environment runs or in which to create the environment.…
