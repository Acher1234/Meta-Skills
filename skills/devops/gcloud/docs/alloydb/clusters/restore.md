# `gcloud alloydb clusters`

Provide commands for managing AlloyDB clusters. Back to [clusters](../clusters.md).

### `restore`  ⚠️ write

Restore an AlloyDB cluster from a given backup or a source cluster and a timestamp.

```bash
gcloud alloydb clusters restore CLUSTER (--backup \| --backupdr-backup) --region
gcloud alloydb clusters restore my-cluster --region=us-central1 --backup=my-backup
gcloud alloydb clusters restore my-cluster --region=us-central1                 --source-cluster=old-cluster                 --point-in-time=2012-11-15T16:19:00.094Z
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--backupdr-backup`: Backup DR backup to restore from. This is a resource path of the form…
- `--backup`: AlloyDB backup to restore from. This must either be the full backup name…
- `--source-cluster`: AlloyDB source cluster to restore from. This must either be the full cluster…
- `--point-in-time`: Point in time to restore to, in RFC 3339 format. For example,…

Flags: `--allocated-ip-range-name`, `--async`, `--backupdr-data-source`, `--enable-dataplex-integration`, `--enable-private-service-connect`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--network`, `--tags`
