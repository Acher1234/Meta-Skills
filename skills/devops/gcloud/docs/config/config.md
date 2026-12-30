# `gcloud config`

View and edit Google Cloud CLI properties. Back to [index](index.md).

### `get`

Print the value of a Google Cloud CLI property.

```bash
gcloud config get SECTION/PROPERTY
```

### `list`

List Google Cloud CLI properties for the currently active configuration.

```bash
gcloud config list [SECTION/PROPERTY]
```

Flags: `--all`, `--filter`, `--limit`, `--sort-by`

### `set`  ⚠️ write

Set a Google Cloud CLI property.

```bash
gcloud config set SECTION/PROPERTY VALUE
```

Flags: `--installation`

### `unset`  ⚠️ write

Unset a Google Cloud CLI property.

```bash
gcloud config unset SECTION/PROPERTY
```

Flags: `--installation`
