# `gcloud network-security url-lists`

Manage Network Security Url Lists. Back to [index](index.md).

### `delete`  ⚠️ write

Delete Url List.

```bash
gcloud network-security url-lists delete URL_LIST
gcloud network-security url-lists delete my-url-list --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `export`

Export Url List.

```bash
gcloud network-security url-lists export URL_LIST
gcloud network-security url-lists export my-url-list --destination=my-url-list.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import Url List.

```bash
gcloud network-security url-lists import URL_LIST
gcloud network-security url-lists import my-url-list --source=my-url-list.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List Url Lists.

```bash
gcloud network-security url-lists list --location
gcloud network-security url-lists list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
