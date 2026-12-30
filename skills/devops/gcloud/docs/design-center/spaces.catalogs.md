# `gcloud design-center spaces catalogs`

Manage catalog resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a catalog.

```bash
gcloud design-center spaces catalogs create CATALOG
gcloud design-center spaces catalogs create my-catalog --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs create projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog
```

- `--location`: The location id of the catalog resource. To set the `location` attribute: *…
- `--space`: The space id of the catalog resource. To set the `space` attribute: * provide…

Flags: `--description`, `--display-name`

### `delete`  ⚠️ write

Delete a catalog.

```bash
gcloud design-center spaces catalogs delete CATALOG
gcloud design-center spaces catalogs delete my-catalog --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs delete projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog
```

- `--location`: The location id of the catalog resource. To set the `location` attribute: *…
- `--space`: The space id of the catalog resource. To set the `space` attribute: * provide…

Flags: `--async`, `--force`

### `describe`

Describe a catalog.

```bash
gcloud design-center spaces catalogs describe CATALOG
gcloud design-center spaces catalogs describe my-catalog --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs describe projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog
```

- `--location`: The location id of the catalog resource. To set the `location` attribute: *…
- `--space`: The space id of the catalog resource. To set the `space` attribute: * provide…

### `list`

List catalogs.

```bash
gcloud design-center spaces catalogs list --space
gcloud design-center spaces catalogs list --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs list --space=my-space --project=my-project --location=us-central1 --filter="displayName:my-catalog*"
```

- `--space`: ID of the space or fully qualified identifier for the space. To set the…
- `--location`: The location id of the space resource. To set the `location` attribute: *…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a catalog.

```bash
gcloud design-center spaces catalogs update CATALOG
gcloud design-center spaces catalogs update my-catalog --space=my-space --project=my-project --location=us-central1 --display-name="My New Catalog Name"
gcloud design-center spaces catalogs update projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog --display-name="My New Catalog Name"
```

- `--location`: The location id of the catalog resource. To set the `location` attribute: *…
- `--space`: The space id of the catalog resource. To set the `space` attribute: * provide…
- `--display-name`: The catalog display name.

Flags: `--description`
