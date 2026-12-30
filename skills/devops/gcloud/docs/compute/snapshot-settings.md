# `gcloud compute snapshot-settings`

Describe and update Compute Engine snapshot settings. Back to [index](index.md).

### `describe`

Describe snapshot settings.

```bash
gcloud compute snapshot-settings describe
gcloud compute snapshot-settings describe --project=my-project
```

### `update`  ⚠️ write

Update snapshot settings.

```bash
gcloud compute snapshot-settings update
gcloud compute snapshot-settings update --storage-location-policy=nearest-multi-region
gcloud compute snapshot-settings update --storage-location-policy=local-region
```

- `--storage-location-policy`: The storage location policy. For more information, refer to the snapshot…

Flags: `--async`, `--storage-location-names`
