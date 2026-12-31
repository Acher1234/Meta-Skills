# `gcloud artifacts versions`

Manage Artifact Registry package versions. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an Artifact Registry package version.

```bash
gcloud artifacts versions delete VERSION
gcloud artifacts versions delete 1.0.0 --package=my-pkg
```

- `--location`: Location of the version. Overrides the default artifacts/location property…
- `--package`: The package associated with the version. To set the `package` attribute: *…

Flags: `--async`, `--delete-tags`, `--repository`

### `describe`

Describe an Artifact Registry package version.

```bash
gcloud artifacts versions describe VERSION
gcloud artifacts versions describe 1.0.0 --package=my-pkg
```

- `--location`: Location of the version. Overrides the default artifacts/location property…
- `--package`: The package associated with the version. To set the `package` attribute: *…

Flags: `--repository`, `--show-package-vulnerability`

### `export`

Export an Artifact Registry package version.

```bash
gcloud artifacts versions export VERSION --gcs-destination
gcloud artifacts versions export 1.0.0 --package=my-pkg --gcs-destination=gs://my-bucket/sub-folder
```

- `--gcs-destination`: Google Cloud Storage path to export the artifact to.
- `--location`: Location of the version. To set the `location` attribute: * provide the…
- `--package`: Package of the version. To set the `package` attribute: * provide the argument…

Flags: `--repository`

### `list`

List Artifact Registry package versions.

```bash
gcloud artifacts versions list --package
gcloud artifacts versions list --limit=5
gcloud artifacts versions list --package=my_pkg --filter='name="projects/my-project/locations/us/repositories/my-repo/packages/my_pkg/versions/1.0-SNAPSHOT"'
```

- `--package`: List all versions in a specified artifact, such as a container image or a…
- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--page-size`, `--repository`, `--sort-by`

### `update`  ⚠️ write

Update annotations on an Artifact Registry package version.

```bash
gcloud artifacts versions update VERSION
gcloud artifacts versions update 1.0.0 --package=my-pkg --annotations=key1=value1,key2=value2
gcloud artifacts versions update 1.0.0 --package=my-pkg --annotations={}
```

- `--location`: Location of the version. Overrides the default artifacts/location property…
- `--package`: The package associated with the version. To set the `package` attribute: *…
- `--annotations`: List of annotations in the format of KEY=VALUE pairs to add, update, or…

Flags: `--repository`
