# `gcloud spanner instance-configs`

Manage Cloud Spanner instance configs. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud Spanner instance configuration.

```bash
gcloud spanner instance-configs create INSTANCE_CONFIG
gcloud spanner instance-configs create custom-instance-config --clone-config=nam3 --add-replicas=location=us-east4,type=READ_ONLY
gcloud spanner instance-configs create custom-instance-config1 --clone-config=custom-instance-config --add-replicas=location=us-east1,type=READ_ONLY --skip-replicas=location=us-east4,type=READ_ONLY
```

- `--clone-config`: The ID of the instance config, based on which this configuration is created.…
- `--add-replicas`: Add new replicas while cloning from the source config.
- `--skip-replicas`: Skip replicas from the source config while cloning. Each replica in the list…

Flags: `--async`, `--base-config`, `--display-name`, `--etag`, `--labels`, `--replicas`, `--validate-only`

### `delete`  ⚠️ write

Delete a Cloud Spanner instance configuration.

```bash
gcloud spanner instance-configs delete INSTANCE_CONFIG
gcloud spanner instance-configs delete custom-instance-config
```

Flags: `--etag`, `--validate-only`

### `describe`

Describe a Cloud Spanner instance configuration.

```bash
gcloud spanner instance-configs describe INSTANCE_CONFIG
gcloud spanner instance-configs describe regional-us-central1
gcloud spanner instance-configs describe nam-eur-asia1
```

### `list`

List the available Cloud Spanner instance configurations.

```bash
gcloud spanner instance-configs list
gcloud spanner instance-configs list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Cloud Spanner instance configuration.

```bash
gcloud spanner instance-configs update INSTANCE_CONFIG
gcloud spanner instance-configs update custom-instance-config --display-name=nam3-RO-us-central1
gcloud spanner instance-configs update custom-instance-config --update-labels=k0=value1,k1=value2 --remove-labels=k3
```

- `--display-name`: The name of this instance configuration as it appears in UIs.
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--async`, `--etag`, `--validate-only` (+1 more: `--help`)
