# `gcloud compute images`

List, create, and delete Compute Engine images. Back to [images](../images.md).

### `update`  ⚠️ write

Update a Compute Engine image.

```bash
gcloud compute images update IMAGE_NAME
gcloud compute images update example-image --update-labels=k0=value1,k1=value2 --remove-labels=k3
gcloud compute images list --filter='labels.k1:value2'
```

- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--remove-labels`: List of label keys to remove. If a label does not exist it is silently…

Flags: `--architecture`, `--description`, `--family` (+1 more: `--help`)
