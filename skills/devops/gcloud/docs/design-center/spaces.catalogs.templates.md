# `gcloud design-center spaces catalogs templates`

Manage catalog template resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a catalog template.

```bash
gcloud design-center spaces catalogs templates create TEMPLATE --template-category
gcloud design-center spaces catalogs templates create my-template --catalog=my-catalog --space=my-space --project=my-project --location=us-central1 --template-category=application-template
gcloud design-center spaces catalogs templates create projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/templates/my-template --template-category=application-template
```

- `--template-category`: The category of the Application Design Center application template.…
- `--location`: The location id of the template resource. To set the `location` attribute: *…
- `--catalog`: The catalog id of the template resource. To set the `catalog` attribute: *…
- `--space`: The space id of the template resource. To set the `space` attribute: * provide…

Flags: `--description`, `--display-name`, `--type`

### `delete`  ⚠️ write

Delete a catalog template.

```bash
gcloud design-center spaces catalogs templates delete TEMPLATE
gcloud design-center spaces catalogs templates delete my-template --catalog=my-catalog --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs templates delete projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/templates/my-template
```

- `--location`: The location id of the template resource. To set the `location` attribute: *…
- `--catalog`: The catalog id of the template resource. To set the `catalog` attribute: *…
- `--space`: The space id of the template resource. To set the `space` attribute: * provide…

Flags: `--async`, `--force`

### `describe`

Describe a catalog template.

```bash
gcloud design-center spaces catalogs templates describe TEMPLATE
gcloud design-center spaces catalogs templates describe my-template --catalog=my-catalog --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs templates describe projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/templates/my-template
```

- `--location`: The location id of the template resource. To set the `location` attribute: *…
- `--catalog`: The catalog id of the template resource. To set the `catalog` attribute: *…
- `--space`: The space id of the template resource. To set the `space` attribute: * provide…

### `list`

List catalog templates.

```bash
gcloud design-center spaces catalogs templates list --catalog
gcloud design-center spaces catalogs templates list --catalog=my-catalog --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs templates list --catalog=my-catalog --space=my-space --project=my-project --location=us-central1 --filter="displayName:my-template*"
```

- `--catalog`: ID of the catalog or fully qualified identifier for the catalog. To set the…
- `--location`: The location id of the catalog resource. To set the `location` attribute: *…
- `--space`: The space id of the catalog resource. To set the `space` attribute: * provide…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a catalog template.

```bash
gcloud design-center spaces catalogs templates update TEMPLATE
gcloud design-center spaces catalogs templates update my-template --catalog=my-catalog --space=my-space --project=my-project --location=us-central1 --display-name="My New Template Name"
```

- `--location`: The location id of the template resource. To set the `location` attribute: *…
- `--catalog`: The catalog id of the template resource. To set the `catalog` attribute: *…
- `--space`: The space id of the template resource. To set the `space` attribute: * provide…
- `--display-name`: The display name of a catalog template.

Flags: `--description`, `--template-category`, `--type`
