# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `add-labels`  ⚠️ write

Add labels to Google Compute Engine images.

```bash
gcloud compute images add-labels IMAGE_NAME --labels
gcloud compute images add-labels example-image --labels=k0=v0,k1=v1
gcloud compute images list --filter='labels.k1:v2'
```

- `--labels`: A list of labels to add.
