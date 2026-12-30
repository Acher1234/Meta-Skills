# `gcloud compute project-zonal-metadata`

Describe and update project zonal metadata. Back to [index](index.md).

### `add`  ⚠️ write

Add or update project zonal metadata.

```bash
gcloud compute project-zonal-metadata add --metadata --zone
gcloud compute project-zonal-metadata add --metadata=key=value
```

- `--zone`: The zone in which you want to add or update project zonal metadata
- `--metadata`: The project zonal metadata key-value pairs that you want to add or update

### `describe`

Describe project zonal metadata.

```bash
gcloud compute project-zonal-metadata describe --zone
gcloud compute project-zonal-metadata describe --zone=us-central1-a --project=my-gcp-project
```

- `--zone`: Zone for project zonal metadata

### `remove`  ⚠️ write

Remove project zonal metadata.

```bash
gcloud compute project-zonal-metadata remove --zone
gcloud compute project-zonal-metadata remove --keys=key --zone=us-central1-a --project=my-gcp-project
```

- `--zone`: The zone in which you want to remove project zonal metadata
- `--keys`: The keys for which you want to remove project zonal metadata

Flags: `--all`
