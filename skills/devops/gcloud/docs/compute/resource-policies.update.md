# `gcloud compute resource-policies update`

Update Compute Engine Resource Policies. Back to [index](index.md).

### `instance-schedule`  ⚠️ write

Update a Compute Engine Instance Schedule Resource Policy.

```bash
gcloud compute resource-policies update instance-schedule NAME
gcloud compute resource-policies update instance-schedule NAME     --region=REGION --timezone=UTC     --vm-start-schedule="0 7 * * *"     --vm-stop-schedule="0 17 * * *"
```

- `--region`: Region of the resource policy to operate on. If not specified, you might be…
- `--timezone`: Timezone used in interpreting schedule. The value of this field must be a time…
- `--vm-start-schedule`: Schedule for starting the instance, specified using standard CRON format.
- `--vm-stop-schedule`: Schedule for stopping the instance, specified using standard CRON format.

Flags: `--description`, `--end-date`, `--initiation-date`

### `snapshot-schedule`  ⚠️ write

Update a Compute Engine Snapshot Schedule Resource Policy.

```bash
gcloud compute resource-policies update snapshot-schedule NAME
gcloud compute resource-policies update snapshot-schedule my-resource-policy --region=REGION --start-time=13:00 --daily-schedule
```

- `--region`: Region of the resource policy to operate on. If not specified, you might be…
- `--start-time`: Start time for the disk snapshot schedule in UTC. For example,…
- `--daily-schedule`: Start the snapshot schedule once every day at the UTC time specified by…

Flags: `--description`, `--hourly-schedule`, `--max-retention-days`, `--on-source-disk-delete`, `--snapshot-labels`, `--weekly-schedule`, `--weekly-schedule-from-file`
