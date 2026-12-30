# `gcloud artifacts tags`

Manage Artifact Registry tags. Back to [index](index.md).

### `create`  ⚠️ write

Create an Artifact Registry tag.

```bash
gcloud artifacts tags create TAG --version
gcloud artifacts tags create my-tag --version=1.0.0 --package=my-pkg
```

- `--version`: The version associated with the tag.
- `--location`: Location of the tag. Overrides the default artifacts/location property value…
- `--package`: The package associated with the tag. To set the `package` attribute: * provide…

Flags: `--repository`

### `delete`  ⚠️ write

Delete an Artifact Registry tag.

```bash
gcloud artifacts tags delete TAG
gcloud artifacts tags delete my-tag --package=my-pkg
```

- `--location`: Location of the tag. Overrides the default artifacts/location property value…
- `--package`: The package associated with the tag. To set the `package` attribute: * provide…

Flags: `--repository`

### `export`

Export an Artifact Registry package version by tag.

```bash
gcloud artifacts tags export TAG --gcs-destination
gcloud artifacts tags export t1 --package=my-pkg --gcs-destination=gs://my-bucket/sub-folder
```

- `--gcs-destination`: Google Cloud Storage path to export the artifact to.
- `--location`: Location of the tag. To set the `location` attribute: * provide the argument…
- `--package`: Package of the tag. To set the `package` attribute: * provide the argument…

Flags: `--repository`

### `list`

List Artifact Registry tags.

```bash
gcloud artifacts tags list --package
gcloud artifacts tags list --package=my-package
gcloud artifacts tags list --package=my-package --limit=5
```

- `--package`: List all tags in a specified artifact, such as a container image or a language…
- `--location`: Location of the repository. To set the `location` attribute: * provide the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--repository`, `--sort-by`

### `update`  ⚠️ write

Update an Artifact Registry tag.

```bash
gcloud artifacts tags update TAG --version
gcloud artifacts tags update my-tag --version=1.0.0 --package=my-pkg
```

- `--version`: The version associated with the tag.
- `--location`: Location of the tag. Overrides the default artifacts/location property value…
- `--package`: The package associated with the tag. To set the `package` attribute: * provide…

Flags: `--repository`
