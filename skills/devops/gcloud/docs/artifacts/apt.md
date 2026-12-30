# `gcloud artifacts apt`

Manage Artifact Registry Debian packages. Back to [index](index.md).

### `import`  ⚠️ write

Import one or more Debian packages into an artifact repository.

```bash
gcloud artifacts apt import [REPOSITORY] --gcs-source
gcloud artifacts apt import my-repo --location=us-central1 --gcs-source=gs://my-bucket/path/to/my-package.deb
gcloud artifacts apt import my-repo --location=us-central1 --gcs-source=gs://my-bucket/path/to/my-package.deb,gs://my-bucket/path/to/other-package.deb
```

- `--gcs-source`: The Google Cloud Storage location of a package to import. To import multiple…
- `--location`: Location of the repository. To set the `location` attribute: * provide the…

Flags: `--async`

### `upload`  ⚠️ write

Upload a Debian package to an artifact repository.

```bash
gcloud artifacts apt upload [REPOSITORY] --source
gcloud artifacts apt upload my-repo --location=us-central1 --source=my-package.deb
```

- `--source`: The path of a package to upload.
- `--location`: Location of the repository. To set the `location` attribute: * provide the…

Flags: `--async`
