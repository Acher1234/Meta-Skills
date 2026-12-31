# `gcloud infra-manager previews`

Manage Preview resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a preview.

```bash
gcloud infra-manager previews create PREVIEW
gcloud infra-manager previews create projects/p1/locations/us-central1/previews/my-preview --gcs-source="gs://my-bucket" --input-values="project=p1,region=us-central1"
gcloud infra-manager previews create projects/p1/locations/us-central1/previews/my-preview --git-source-repo="https://github.com/examples/repository.git" --git-source-directory="staging/compute" --git-source-ref="mainline"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--gcs-source`: URI of an object in Google Cloud Storage. e.g. `gs://{bucket}/{object}`…
- `--input-values`: Input variable values for the Terraform blueprint. It only accepts (key,…
- `--git-source-repo`: Repository URL. Example: 'https://github.com/examples/repository.git' Use in…
- `--git-source-directory`: Subdirectory inside the repository. Example: 'staging/my-package' Use in…

Flags: `--annotations`, `--artifacts-gcs-bucket`, `--async`, `--deployment`, `--git-source-ref`, `--ignore-file`, `--inputs-file`, `--labels`, `--local-source`, `--preview-mode`, `--service-account`, `--tf-version-constraint`, `--worker-pool`

### `delete`  ⚠️ write

Delete previews.

```bash
gcloud infra-manager previews delete PREVIEW
gcloud infra-manager previews delete projects/example-project/locations/us-central1/previews/example-preview
```

- `--location`: locations TBD To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe previews.

```bash
gcloud infra-manager previews describe PREVIEW
gcloud infra-manager previews describe projects/p1/locations/us-central1/previews/example-preview
```

- `--location`: locations TBD To set the `location` attribute: * provide the argument…

### `export`

Export preview results.

```bash
gcloud infra-manager previews export PREVIEW
gcloud infra-manager previews export projects/p1/locations/us-central1/previews/my-preview
```

- `--location`: The Cloud location for the preview. To set the `location` attribute: * provide…

Flags: `--file`

### `list`

List previews.

```bash
gcloud infra-manager previews list
gcloud infra-manager previews list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
