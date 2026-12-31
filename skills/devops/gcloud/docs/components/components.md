# `gcloud components`

List, install, update, or remove Google Cloud CLI components. Back to [index](index.md).

### `install`  ⚠️ write

Install one or more Google Cloud CLI components.

```bash
gcloud components install COMPONENT-IDS …
gcloud components install COMPONENT-1 COMPONENT-2
```

### `list`

List the status of all Google Cloud CLI components.

```bash
gcloud components list
```

Flags: `--filter`, `--limit`, `--only-local-state`, `--show-platform`, `--show-versions`, `--sort-by`

### `reinstall`  ⚠️ write

Reinstall the Google Cloud CLI with the same components you have now.

```bash
gcloud components reinstall
```

### `remove`  ⚠️ write

Remove one or more installed components.

```bash
gcloud components remove COMPONENT_ID …
gcloud components remove COMPONENT-1 COMPONENT-2
```

### `update`  ⚠️ write

Update all of your installed components to the latest version.

```bash
gcloud components update
gcloud components update
gcloud components update --version=1.2.3
```

- `--version`: An optional Google Cloud CLI version to update your components to. By default,…
