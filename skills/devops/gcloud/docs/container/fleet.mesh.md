# `gcloud container fleet mesh`

Manage Service Mesh Feature. Back to [index](index.md).

### `describe`

Describe the status of Service Mesh Feature resource.

```bash
gcloud container fleet mesh describe
```

### `disable`  ⚠️ write

Disable Service Mesh Feature.

```bash
gcloud container fleet mesh disable
```

Flags: `--fleet-default-member-config`, `--force`

### `enable`  ⚠️ write

Enable Service Mesh Feature.

```bash
gcloud container fleet mesh enable
```

Flags: `--fleet-default-member-config`

### `update`  ⚠️ write

Update the configuration of the Service Mesh Feature.

```bash
gcloud container fleet mesh update (--fleet-default-member-config)
```

- `--fleet-default-member-config`: The path to a service-mesh.yaml configuration file. To enable the Service Mesh…
- `--location`: Location for the memberships. To set the `location` attribute: * provide the…

Flags: `--config-api`, `--control-plane`, `--management`, `--memberships`, `--origin`
