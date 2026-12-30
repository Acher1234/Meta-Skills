# `gcloud compute resource-policies create`

Create Compute Engine Resource Policies. Back to [index](index.md).

### `disk-consistency-group`  ⚠️ write

Create a Compute Engine Disk Consistency Group resource policy.

```bash
gcloud compute resource-policies create disk-consistency-group NAME
gcloud compute resource-policies create disk-consistency-group my-resource-policy --region=REGION
```

- `--region`: Region of the resource policy to operate on. If not specified, you might be…

Flags: `--description`

### `group-placement`  ⚠️ write

Create a Compute Engine group placement resource policy.

```bash
gcloud compute resource-policies create group-placement NAME
gcloud compute resource-policies create group-placement my-resource-policy --region=REGION --availability-domain-count=2
```

- `--region`: Region of the resource policy to operate on. If not specified, you might be…
- `--availability-domain-count`: Number of availability domain in the group placement policy.

Flags: `--accelerator-topology-mode`, `--collocation`, `--description`, `--gpu-topology`, `--vm-count`

### `instance-schedule`  ⚠️ write

Create a Compute Engine instance schedule resource policy.

```bash
gcloud compute resource-policies create instance-schedule NAME
gcloud compute resource-policies create instance-schedule my-resource-policy --description="daily policy" --vm-start-schedule="0 8 * * *" --vm-stop-schedule="0 17 * * *" --timezone="UTC" --region=REGION
gcloud compute resource-policies create instance-schedule my-resource-policy --description="limited daily policy" --vm-start-schedule="0 8 * * *" --vm-stop-schedule="0 17 * * *" --timezone="UTC" --region=REGION --initiation-date="2021-01-01T00:00:00.000Z" --end-date="2021-02-01T00:00:00.000Z"
```

- `--region`: Region of the resource policy to operate on. If not specified, you might be…
- `--description`: An optional, textual description for the backend.
- `--vm-start-schedule`: Schedule for starting the instance, specified using standard CRON format.
- `--vm-stop-schedule`: Schedule for stopping the instance, specified using standard CRON format.
- `--timezone`: Timezone used in interpreting schedule. The value of this field must be a time…

Flags: `--end-date`, `--initiation-date`

### `snapshot-schedule`  ⚠️ write

Create a Compute Engine Snapshot Schedule Resource Policy.

```bash
gcloud compute resource-policies create snapshot-schedule NAME --max-retention-days
gcloud compute resource-policies create snapshot-schedule my-resource-policy --region=REGION --start-time=13:00 --daily-schedule --max-retention-days=1
```

- `--max-retention-days`: Maximum number of days snapshot can be retained.
- `--region`: Region of the resource policy to operate on. If not specified, you might be…
- `--start-time`: Start time for the disk snapshot schedule in UTC. For example,…
- `--daily-schedule`: Start the snapshot schedule once every day at the UTC time specified by…

Flags: `--description`, `--guest-flush`, `--hourly-schedule`, `--on-source-disk-delete`, `--snapshot-labels`, `--storage-location`, `--weekly-schedule`, `--weekly-schedule-from-file`

### `workload-policy`  ⚠️ write

Create a Compute Engine workload resource policy.

```bash
gcloud compute resource-policies create workload-policy NAME --type
gcloud compute resource-policies create workload-policy NAME --type=TYPE
```

- `--type`: Type of the workload policy defining the high-level intent of the cluster.…
- `--region`: Region of the resource policy to operate on. If not specified, you might be…

Flags: `--accelerator-topology`, `--accelerator-topology-mode`, `--description`, `--max-topology-distance`
