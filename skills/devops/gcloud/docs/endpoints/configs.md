# `gcloud endpoints configs`

View configurations for various services. Back to [index](index.md).

### `describe`

Describes the configuration for a given version of a service.

```bash
gcloud endpoints configs describe CONFIG_ID
```

Flags: `--service`

### `list`

Lists the configurations for a given service.

```bash
gcloud endpoints configs list --service
```

- `--service`: The name of service for which to list existing configurations.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
