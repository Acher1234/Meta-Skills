# `gcloud design-center spaces shared-templates revisions`

Manage shared template revision resources. Back to [index](index.md).

### `describe`

Describe a shared template revision.

```bash
gcloud design-center spaces shared-templates revisions describe REVISION
gcloud design-center spaces shared-templates revisions describe my-revision --shared-template=my-shared-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces shared-templates revisions describe projects/my-project/locations/us-central1/spaces/my-space/sharedTemplates/my-shared-template/revisions/my-revision
```

- `--location`: The location id of the revision resource. To set the location attribute: *…
- `--shared-template`: The sharedTemplate id of the revision resource. To set the shared-template…
- `--space`: The space id of the revision resource. To set the space attribute: * provide…
- `--project`: The project id of the revision resource. To set the project attribute: *…

Flags: `--google-catalog`

### `list`

List shared template revisions.

```bash
gcloud design-center spaces shared-templates revisions list --shared-template
gcloud design-center spaces shared-templates revisions list --shared-template=my-shared-template --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces shared-templates revisions list --shared-template=projects/my-project/locations/us-central1/spaces/my-space/sharedTemplates/my-shared-template
```

- `--shared-template`: ID of the sharedTemplate or fully qualified identifier for the sharedTemplate.…
- `--location`: The location id of the sharedTemplate resource. To set the location attribute:…
- `--space`: The space id of the sharedTemplate resource. To set the space attribute: *…
- `--project`: The project id of the sharedTemplate resource. To set the project attribute: *…

Flags: `--filter`, `--google-catalog`, `--limit`, `--page-size`, `--sort-by`, `--uri`
