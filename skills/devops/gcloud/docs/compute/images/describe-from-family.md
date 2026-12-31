# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `describe-from-family`

Describe the latest image from an image family.

```bash
gcloud compute images describe-from-family IMAGE_NAME
gcloud compute images describe-from-family debian-9 --project=debian-cloud
```

- `--zone`: Zone to query. Returns the latest image available in the image family for the…
