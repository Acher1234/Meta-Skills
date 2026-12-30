# `gcloud design-center spaces catalogs templates revisions`

Manage catalog template revision resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new catalog template revision.

```bash
gcloud design-center spaces catalogs templates revisions create REVISION (--application-template-revision-source \| --gcs-source-uri)
gcloud design-center spaces catalogs templates revisions create my-revision --project=my-project --location=us-central1 \
gcloud design-center spaces catalogs templates revisions create projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/templates/my-template/revisions/my-revision \
```

- `--application-template-revision-source`: Application template revision to use as source. Example:…
- `--gcs-source-uri`: Google Cloud Storage URI for source. Example: `gs://my-bucket/my-template`.
- `--location`: The Cloud location for the revision. To set the `location` attribute: *…

Flags: `--async`, `--catalog`, `--description`, `--developer-connect-repo`, `--developer-connect-repo-dir`, `--developer-connect-repo-ref`, `--git-source-dir`, `--git-source-ref-tag`, `--git-source-repo`, `--metadata`, `--oci-repo-uri`, `--oci-repo-version`, `--space`, `--template`

### `delete`  ⚠️ write

Delete a catalog template revision.

```bash
gcloud design-center spaces catalogs templates revisions delete REVISION
gcloud design-center spaces catalogs templates revisions delete my-revision --template=my-template --catalog=my-catalog --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs templates revisions delete projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/templates/my-template/revisions/my-revision
```

- `--location`: The location id of the revision resource. To set the `location` attribute: *…
- `--template`: The template id of the revision resource. To set the `template` attribute: *…
- `--catalog`: The catalog id of the revision resource. To set the `catalog` attribute: *…
- `--space`: The space id of the revision resource. To set the `space` attribute: * provide…

Flags: `--async`

### `describe`

Describe a catalog template revision.

```bash
gcloud design-center spaces catalogs templates revisions describe REVISION
gcloud design-center spaces catalogs templates revisions describe my-revision --template=my-template --catalog=my-catalog --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs templates revisions describe projects/my-project/locations/us-central1/spaces/my-space/catalogs/my-catalog/templates/my-template/revisions/my-revision
```

- `--location`: The location id of the revision resource. To set the `location` attribute: *…
- `--template`: The template id of the revision resource. To set the `template` attribute: *…
- `--catalog`: The catalog id of the revision resource. To set the `catalog` attribute: *…
- `--space`: The space id of the revision resource. To set the `space` attribute: * provide…

### `list`

List catalog template revisions.

```bash
gcloud design-center spaces catalogs templates revisions list --template
gcloud design-center spaces catalogs templates revisions list --template=my-template --catalog=my-catalog --space=my-space --project=my-project --location=us-central1
gcloud design-center spaces catalogs templates revisions list --template=my-template --catalog=my-catalog --space=my-space --project=my-project --location=us-central1 --limit=10
```

- `--template`: ID of the template or fully qualified identifier for the template. To set the…
- `--location`: The location id of the template resource. To set the `location` attribute: *…
- `--catalog`: The catalog id of the template resource. To set the `catalog` attribute: *…
- `--space`: The space id of the template resource. To set the `space` attribute: * provide…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`
