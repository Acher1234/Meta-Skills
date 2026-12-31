# `gcloud datastream locations`

Manage Datastream location resources. Back to [index](index.md).

### `describe`

Show details about the location.

```bash
gcloud datastream locations describe LOCATION
gcloud datastream locations describe my-location
```

Flags: `--endpoint-mode`

### `fetch-static-ips`  ⚠️ write

List Datastream static ips per location.

```bash
gcloud datastream locations fetch-static-ips LOCATION
gcloud datastream locations fetch-static-ips my-location
```

Flags: `--endpoint-mode`

### `list`

List Datastream locations.

```bash
gcloud datastream locations list
gcloud datastream locations list
```

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
