# `gcloud config configurations`

Manage the set of gcloud named configurations. Back to [index](index.md).

### `activate`  ⚠️ write

Activates an existing named configuration.

```bash
gcloud config configurations activate CONFIGURATION_NAME
gcloud config configurations activate my-config
gcloud config list --all
```

### `create`  ⚠️ write

Creates a new named configuration.

```bash
gcloud config configurations create CONFIGURATION_NAME
gcloud config configurations create my-config
```

Flags: `--activate`

### `delete`  ⚠️ write

Deletes a named configuration.

```bash
gcloud config configurations delete CONFIGURATION_NAMES …
gcloud config configurations delete my-config
gcloud config configurations delete my-config1 my-config2
```

### `describe`

Describes a named configuration by listing its properties.

```bash
gcloud config configurations describe CONFIGURATION_NAME
gcloud config configurations describe my-config
gcloud config configurations activate my-config
```

Flags: `--all`

### `list`

Lists existing named configurations.

```bash
gcloud config configurations list
gcloud config configurations list
```

Flags: `--filter`, `--limit`, `--sort-by`

### `rename`  ⚠️ write

Renames a named configuration.

```bash
gcloud config configurations rename CONFIGURATION_NAME --new-name
gcloud config configurations rename my-config --new-name=new-config
```

- `--new-name`: Specifies the new name of the configuration.
