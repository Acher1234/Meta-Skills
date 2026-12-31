# `gcloud artifacts yum`

Manage Artifact Registry RPM packages. Back to [index](index.md).

### `import`  ⚠️ write

Import one or more RPM packages into an artifact repository.

```bash
gcloud artifacts yum import [REPOSITORY] --gcs-source
gcloud artifacts yum import my-repo --location=us-central1 --gcs-source=gs://my-bucket/path/to/my-package.rpm
gcloud artifacts yum import my-repo --location=us-central1 --gcs-source=gs://my-bucket/path/to/my-package.rpm,gs://my-bucket/path/to/other-package.rpm
```

- `--gcs-source`: The Google Cloud Storage location of a package to import. To import multiple…
- `--location`: Location of the repository. To set the `location` attribute: * provide the…

Flags: `--async`

### `upload`  ⚠️ write

Upload an RPM package to an artifact repository.

```bash
gcloud artifacts yum upload [REPOSITORY] --source
gcloud artifacts yum upload my-repo --location=us-central1 --source=my-package.rpm
```

- `--source`: The path of a package to upload.
- `--location`: Location of the repository. To set the `location` attribute: * provide the…

Flags: `--async`
