# `gcloud design-center spaces shared-templates`

Manage shared template resources. Back to [index](index.md).

### `describe`

Describe a shared template.

```bash
gcloud design-center spaces shared-templates describe SHARED_TEMPLATE
gcloud design-center spaces shared-templates describe my-shared-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces shared-templates describe projects/my-project/locations/us-central1/spaces/my-space/sharedTemplates/my-shared-template
```

- `--location`: The location id of the sharedTemplate resource. To set the location attribute:…
- `--space`: The space id of the sharedTemplate resource. To set the space attribute: *…
- `--project`: The project id of the sharedTemplate resource. To set the project attribute: *…

Flags: `--google-catalog`

### `list`

List shared templates.

```bash
gcloud design-center spaces shared-templates list (--google-catalog)
gcloud design-center spaces shared-templates list --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces shared-templates list --space=projects/my-project/locations/us-central1/spaces/my-space
```

- `--google-catalog`: If provided, lists all shared template from the Google Catalog. This sets the…
- `--location`: The location id of the space resource. To set the location attribute: *…
- `--space`: ID of the space or fully qualified identifier for the space. To set the space…
- `--project`: The project id of the space resource. To set the project attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
