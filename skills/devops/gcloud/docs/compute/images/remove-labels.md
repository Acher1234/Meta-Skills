# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `remove-labels`  ⚠️ write

Remove labels from Google Compute Engine images.

```bash
gcloud compute images remove-labels IMAGE_NAME (--all \| --labels)
gcloud compute images remove-labels example-image --labels=k0,k1
gcloud compute images list --filter='labels.k1:v2'
```

- `--all`: If set, removes all existing key-value labels from the specified resource.
- `--labels`: Comma-separated list of label keys to remove from the resource.
