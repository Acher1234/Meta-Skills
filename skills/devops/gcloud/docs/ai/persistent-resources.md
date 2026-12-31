# `gcloud ai persistent-resources`

Create and manage Vertex AI persistent resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new persistent resource.

```bash
gcloud ai persistent-resources create --persistent-resource-id
```

- `--persistent-resource-id`: User-specified ID of the Persistent Resource.
- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--config`, `--display-name`, `--enable-custom-service-account`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--network`, `--resource-pool-spec`

### `delete`  ⚠️ write

Delete an active Persistent Resource.

```bash
gcloud ai persistent-resources delete PERSISTENT_RESOURCE
```

- `--region`: Cloud region for the persistent resource. To set the `region` attribute: *…

### `describe`

Get detailed information about a PersistentResource with a given id.

```bash
gcloud ai persistent-resources describe PERSISTENT_RESOURCE
```

- `--region`: Cloud region for the persistent resource. To set the `region` attribute: *…

### `list`

Lists the active persistent resources.

```bash
gcloud ai persistent-resources list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `reboot`  ⚠️ write

Reboot a Persistent Resource.

```bash
gcloud ai persistent-resources reboot PERSISTENT_RESOURCE
```

- `--region`: Cloud region for the persistent resource. To set the `region` attribute: *…
