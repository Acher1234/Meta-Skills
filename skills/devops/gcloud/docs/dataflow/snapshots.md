# `gcloud dataflow snapshots`

A group of subcommands for working with Cloud Dataflow snapshots. Back to [index](index.md).

### `create`  ⚠️ write

Creates a snapshot for a Cloud Dataflow job.

```bash
gcloud dataflow snapshots create --job-id --region
gcloud dataflow snapshots create --job-id=JOB_ID --region=JOB_REGION --snapshot-sources=true --snapshot-ttl=7d
```

- `--region`: The region ID of the snapshot and job's regional endpoint.
- `--job-id`: The job ID to snapshot.
- `--snapshot-sources`: If true, snapshots will also be created for the Cloud Pub/Sub sources of the…
- `--snapshot-ttl`: Time to live for the snapshot.

### `delete`  ⚠️ write

Delete a Cloud Dataflow snapshot.

```bash
gcloud dataflow snapshots delete SNAPSHOT_ID --region
gcloud dataflow snapshots delete SNAPSHOT_ID --region=SNAPSHOT_REGION
```

- `--region`: Region ID of the snapshot regional endpoint.

### `describe`

Describe a Cloud Dataflow snapshot.

```bash
gcloud dataflow snapshots describe SNAPSHOT_ID --region
gcloud dataflow snapshots describe SNAPSHOT_ID --region=SNAPSHOT_REGION
```

- `--region`: Region ID of the snapshot regional endpoint.

### `list`

List all Cloud Dataflow snapshots in a project in the specified region, optionally filtered by job ID.

```bash
gcloud dataflow snapshots list --region
gcloud dataflow snapshots list --region=us-central1
gcloud dataflow snapshots list --job-id=JOB_ID --region=JOB_REGION
```

- `--region`: The region ID of the snapshot and job's regional endpoint.
- `--job-id`: The job ID to use to filter the snapshots list.
