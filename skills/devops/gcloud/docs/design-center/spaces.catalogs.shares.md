# `gcloud design-center spaces catalogs shares`

Manage share resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a share.

```bash
gcloud design-center spaces catalogs shares create SHARE --destination-space
gcloud design-center spaces catalogs shares create my-share --catalog=my-catalog --space=my-space --project=my-project --location=us-central1 --destination-space=my-destination-space
gcloud design-center spaces catalogs shares create projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/shares/my-share --destination-space=my-destination-space
```

- `--destination-space`: ID of the space or fully qualified identifier for the space. To set the…
- `--location`: For resources [share, destination-space], provides fallback value for resource…
- `--catalog`: The catalog id of the share resource. To set the `catalog` attribute: *…
- `--space`: The space id of the share resource. To set the `space` attribute: * provide…

Flags: `--async`

### `delete`  ⚠️ write

Delete a share.

```bash
gcloud design-center spaces catalogs shares delete SHARE
gcloud design-center spaces catalogs shares delete my-share --catalog=my-catalog --space=my-space --location=us-central1
gcloud design-center spaces catalogs shares delete projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/shares/my-share
```

- `--location`: The location id of the share resource. To set the `location` attribute: *…
- `--catalog`: The catalog id of the share resource. To set the `catalog` attribute: *…
- `--space`: The space id of the share resource. To set the `space` attribute: * provide…

Flags: `--async`

### `describe`

Describe a share.

```bash
gcloud design-center spaces catalogs shares describe SHARE
gcloud design-center spaces catalogs shares describe my-share --catalog=my-catalog --space=my-space --location=us-central1
gcloud design-center spaces catalogs shares describe projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/shares/my-share
```

- `--location`: The location id of the share resource. To set the `location` attribute: *…
- `--catalog`: The catalog id of the share resource. To set the `catalog` attribute: *…
- `--space`: The space id of the share resource. To set the `space` attribute: * provide…

### `list`

List shares.

```bash
gcloud design-center spaces catalogs shares list --catalog
gcloud design-center spaces catalogs shares list --catalog=my-catalog --space=my-space --location=us-central1
gcloud design-center spaces catalogs shares list --catalog=my-catalog --space=my-space --location=us-central1 --limit=10
```

- `--catalog`: ID of the catalog or fully qualified identifier for the catalog. To set the…
- `--location`: The location id of the catalog resource. To set the `location` attribute: *…
- `--space`: The space id of the catalog resource. To set the `space` attribute: * provide…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `sync`  ⚠️ write

Sync a share.

```bash
gcloud design-center spaces catalogs shares sync SHARE
gcloud design-center spaces catalogs shares sync my-share --catalog=my-catalog --space=my-space --location=us-central1
gcloud design-center spaces catalogs shares sync projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/shares/my-share
```

- `--location`: The location id of the share resource. To set the `location` attribute: *…
- `--catalog`: The catalog id of the share resource. To set the `catalog` attribute: *…
- `--space`: The space id of the share resource. To set the `space` attribute: * provide…

Flags: `--async`
