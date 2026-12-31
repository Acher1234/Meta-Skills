# `gcloud composer environments user-workloads-config-maps`

Create and manage user workloads ConfigMaps of environment. Back to [index](index.md).

### `create`  ⚠️ write

Create a user workloads ConfigMap.

```bash
gcloud composer environments user-workloads-config-maps create --config-map-file-path --environment
gcloud composer environments user-workloads-config-maps create --environment=env-1 --config-map-file-path=config_map.yaml
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--config-map-file-path`: Path to a local file with a single Kubernetes ConfigMap in YAML format.
- `--location`: Region where Composer environment runs or in which to create the environment.…

### `delete`  ⚠️ write

Delete a user workloads ConfigMap.

```bash
gcloud composer environments user-workloads-config-maps delete [CONFIG_MAP_NAME] --environment
gcloud composer environments user-workloads-config-maps delete config-map-1 --environment=env-1
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--location`: Region where Composer environment runs or in which to create the environment.…

### `describe`

Get details about a user workloads ConfigMap.

```bash
gcloud composer environments user-workloads-config-maps describe [CONFIG_MAP_NAME] --environment
gcloud composer environments user-workloads-config-maps describe config-map-1 --environment=env-1
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--location`: Region where Composer environment runs or in which to create the environment.…

### `list`

List user workloads ConfigMaps.

```bash
gcloud composer environments user-workloads-config-maps list --environment
gcloud composer environments user-workloads-config-maps list --environment=env-1
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--location`: Region where Composer environment runs or in which to create the environment.…

### `update`  ⚠️ write

Update a user workloads ConfigMap.

```bash
gcloud composer environments user-workloads-config-maps update --config-map-file-path --environment
gcloud composer environments user-workloads-config-maps update --environment=env-1 --config-map-file-path=config_map.yaml
```

- `--environment`: ID of the environment or fully qualified identifier for the environment. To…
- `--config-map-file-path`: Path to a local file with a single Kubernetes ConfigMap in YAML format.
- `--location`: Region where Composer environment runs or in which to create the environment.…
