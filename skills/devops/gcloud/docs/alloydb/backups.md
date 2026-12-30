# `gcloud alloydb backups`

Provide commands for managing AlloyDB backups. Back to [index](index.md).

### `create`  ⚠️ write

Creates a new AlloyDB backup within a given project.

```bash
gcloud alloydb backups create BACKUP --cluster --region
gcloud alloydb backups create my-backup --cluster=my-cluster --region=us-central1
gcloud alloydb backups create projects/my-project/locations/us-west1/backups/my-backup --cluster=my-cluster --region=us-central1
```

- `--region`: The region of the cluster to backup.
- `--cluster`: AlloyDB cluster ID

Flags: `--async`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--tags`

### `delete`  ⚠️ write

Deletes an AlloyDB backup within a given project.

```bash
gcloud alloydb backups delete BACKUP --region
gcloud alloydb backups delete my-backup --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…

Flags: `--async`

### `describe`

Describes an AlloyDB backup in a given project and region.

```bash
gcloud alloydb backups describe BACKUP --region
gcloud alloydb backups describe my-backup --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…

### `list`

Lists AlloyDB backups in a given project.

```bash
gcloud alloydb backups list
gcloud alloydb backups list --region=us-central1
gcloud alloydb backups list --region=us-central1 --format="table(name, size_bytes)"
```

- `--region`: Regional location (e.g. asia-east1, us-east1). See the full list of regions at…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
