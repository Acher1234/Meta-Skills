# `gcloud compute image-views`

Read image-view resources with regional context. Back to [index](index.md).

### `describe`

Describe a Compute Engine image-view resource.

```bash
gcloud compute image-views describe IMAGE_NAME
gcloud compute image-views describe my-image-view --region=us-central1
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `list`

List Compute Engine image-view resources.

```bash
gcloud compute image-views list [NAME …]
gcloud compute image-views list --region=us-central1
gcloud compute image-views list --region=us-central1 --filter="image.sourceDisk:test-disk-us-central1-ir1"
```

- `--region`: The region of the image-view resources to list. Overrides the default…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--endpoint-mode`, `--limit`, `--page-size`, `--preview-images`, `--regexp`, `--show-deprecated`, `--sort-by`, `--standard-images`, `--uri`
