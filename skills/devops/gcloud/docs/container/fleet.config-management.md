# `gcloud container fleet config-management`

Use the Config Management feature. Back to [index](index.md).

### `describe`

Describe the Config Management feature.

```bash
gcloud container fleet config-management describe
gcloud container fleet config-management describe
gcloud container fleet config-management describe --memberships=example-membership-1,example-membership-2
```

- `--location`: Location for the memberships. To set the `location` attribute: * provide the…
- `--memberships`: IDs of the memberships or fully qualified identifiers for the memberships. To…

Flags: `--filter`, `--sort-by`, `--view`

### `disable`  ⚠️ write

Disable the Config Management feature.

```bash
gcloud container fleet config-management disable
```

- `--location`: Location for the memberships. To set the `location` attribute: * provide the…

Flags: `--all-memberships`, `--fleet-default-member-config`, `--force`, `--memberships`, `--uninstall`

### `enable`  ⚠️ write

Enable the Config Management feature.

```bash
gcloud container fleet config-management enable
```

Flags: `--fleet-default-member-config`

### `update`  ⚠️ write

Update the Config Management feature.

```bash
gcloud container fleet config-management update (--fleet-default-member-config)
gcloud container fleet config-management describe --view=config --memberships=example-membership-1 > config.yaml
gcloud container fleet config-management update --config=config.yaml --memberships=example-membership-1
```

- `--fleet-default-member-config`: Path to YAML file, or `-` to read from stdin, that specifies the…
- `--location`: Location for the memberships. To set the `location` attribute: * provide the…
- `--memberships`: IDs of the memberships or fully qualified identifiers for the memberships. To…
- `--config`: Path to YAML file, or `-` to read from stdin, that specifies the configuration…

Flags: `--all-memberships`, `--origin`, `--version`
