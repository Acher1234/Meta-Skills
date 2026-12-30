# `gcloud alloydb operations`

Provide commands for managing AlloyDB operations. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancels an AlloyDB operation.

```bash
gcloud alloydb operations cancel OPERATION --region
gcloud alloydb operations cancel operation-123456789 --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…

### `delete`  ⚠️ write

Deletes an AlloyDB operation.

```bash
gcloud alloydb operations delete OPERATION --region
gcloud alloydb operations delete operation-123456789 --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…

### `describe`

Describes an AlloyDB operation.

```bash
gcloud alloydb operations describe OPERATION --region
gcloud alloydb operations describe operation-123456789 --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…

### `list`

Lists AlloyDB operations.

```bash
gcloud alloydb operations list
gcloud alloydb operations list --region=us-central1
```

- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…

Flags: `--cluster`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
