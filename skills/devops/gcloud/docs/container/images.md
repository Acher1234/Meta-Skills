# `gcloud container images`

List and manipulate Google Container Registry images. Back to [index](index.md).

### `add-tag`  ⚠️ write

Adds tags to existing image.

```bash
gcloud container images add-tag SRC_IMAGE DEST_IMAGE …
gcloud container images add-tag gcr.io/myproject/myimage:mytag1 gcr.io/myproject/myimage:mytag2
gcloud container images add-tag gcr.io/myproject/myimage@sha256:digest gcr.io/myproject/myimage:mytag2
```

### `delete`  ⚠️ write

Delete existing images.

```bash
gcloud container images delete IMAGE_NAME …
gcloud container images delete <IMAGE_NAME>
gcloud container images delete <IMAGE_NAME> --force-delete-tags
```

- `--force-delete-tags`: If there are tags pointing to an image to be deleted then they must all be…

### `describe`

Lists information about the specified image.

```bash
gcloud container images describe IMAGE_NAME
```

### `list`

List existing images.

```bash
gcloud container images list
gcloud container images list --repository=gcr.io/myproject
gcloud container images list
```

- `--repository`: The name of the repository. Format: *.gcr.io/repository. Defaults to…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-gcr-usage`

List Container Registry usage.

```bash
gcloud container images list-gcr-usage (--folder \| --organization \| --project)
gcloud container images list-gcr-usage --project=my-proj
gcloud container images list-gcr-usage --organization=my-org
```

- `--folder`: Folder ID.
- `--project`: Project ID. The Google Cloud project ID to use for this invocation. If…
- `--organization`: Organization ID.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-tags`

List tags and digests for the specified image.

```bash
gcloud container images list-tags IMAGE_NAME
gcloud container images list-tags gcr.io/myproject/myimage
gcloud container images list-tags gcr.io/myproject/myimage --format=json
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `untag`  ⚠️ write

Remove existing image tags.

```bash
gcloud container images untag IMAGE_NAME …
gcloud container images untag <IMAGE_NAME>
```
