# `gcloud artifacts attachments`

Manage Artifact Registry attachments. Back to [index](index.md).

### `create`  ⚠️ write

Creates an Artifact Registry attachment in a repository.

```bash
gcloud artifacts attachments create ATTACHMENT --attachment-type --files --target
gcloud artifacts attachments create --target=projects/myproject/locations/us-central1/packages/mypackage/versions/sha256:123 --files=/path/to/file/sbom.json
```

- `--attachment-type`: Type of the attachment
- `--target`: Target of the attachment, should be fully qualified version name
- `--files`: Comma-seperated list of files that are part of this attachment
- `--location`: Location of the attachment. To set the `location` attribute: * provide the…

Flags: `--attachment-namespace`, `--repository`

### `delete`  ⚠️ write

Delete an Artifact Registry attachment.

```bash
gcloud artifacts attachments delete ATTACHMENT
gcloud artifacts attachments delete my-attachment
```

- `--location`: Location of the attachment. Overrides the default artifacts/location property…

Flags: `--repository`

### `describe`

Describe an Artifact Registry attachment.

```bash
gcloud artifacts attachments describe ATTACHMENT
gcloud artifacts attachments describe my-attachment
```

- `--location`: Location of the attachment. Overrides the default artifacts/location property…

Flags: `--repository`

### `download`  ⚠️ write

Download an Artifact Registry attachment from a repository.

```bash
gcloud artifacts attachments download ATTACHMENT --destination
gcloud artifacts attachments download my-attachment --destination=/path/to/destination/
gcloud artifacts attachments download my-attachment --destination=/path/to/destination/             --chunk-size=8000
```

- `--destination`: Path where you want to save the downloaded attachment files.
- `--location`: Location of the attachment. To set the `location` attribute: * provide the…
- `--chunk-size`: If specified, the chunk size (bytes) to use for downloading the package.

Flags: `--oci-version-name`, `--parallelism`, `--repository`

### `list`

List Artifact Registry attachments.

```bash
gcloud artifacts attachments list
gcloud artifacts attachments list --limit=5
gcloud artifacts attachments list --target=projects/my-project/locations/us/repositories/my-repo/packages/my-package/versions/sha256:123
```

- `--location`: Location of the repository. Overrides the default artifacts/location property…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--target`: Target for the list of attachments.

Flags: `--filter`, `--page-size`, `--repository`, `--sort-by`
