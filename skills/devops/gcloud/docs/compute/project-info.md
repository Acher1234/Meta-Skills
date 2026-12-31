# `gcloud compute project-info`

Read and manipulate project-level data like quotas and metadata. Back to [index](index.md).

### `add-metadata`  ⚠️ write

Add or update project-wide metadata.

```bash
gcloud compute project-info add-metadata
gcloud compute project-info add-metadata --metadata=important-data="2 plus 2 equals 4"
gcloud compute project-info add-metadata --metadata-from-file=startup-script=./startup.sh
```

- `--metadata`: Metadata to be made available to the guest operating system running on the…
- `--metadata-from-file`: Comma-separated list of key-value pairs where the key is the metadata entry…

### `describe`

Describe the Compute Engine project resource.

```bash
gcloud compute project-info describe
```

### `remove-metadata`  ⚠️ write

Remove project-wide metadata entries.

```bash
gcloud compute project-info remove-metadata
gcloud compute project-info remove-metadata --keys=ssh-keys,startup-script
gcloud compute project-info remove-metadata --all
```

- `--keys`: Project-wide custom metadata keys to remove, specified as a comma-separated…
- `--all`: If set, permanently removes all custom project-wide metadata entries from the…

### `update`  ⚠️ write

Update a Compute Engine project resource.

```bash
gcloud compute project-info update
```

Flags: `--cloud-armor-tier`, `--default-network-tier`
