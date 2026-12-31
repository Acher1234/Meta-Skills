# `gcloud compute disks`

Read and manipulate Compute Engine disks. Back to [disks](../disks.md).

### `stop-group-async-replication`  ⚠️ write

Consistently stops a group of asynchronously replicating disks.

```bash
gcloud compute disks stop-group-async-replication DISK_CONSISTENCY_GROUP_POLICY
gcloud compute disks stop-group-async-replication projects/my-project/regions/us-west1/resourcePolicies/my-policy --zone=us-west1-a
gcloud compute disks stop-group-async-replication projects/my-project/regions/us-west1/resourcePolicies/my-policy --zone=us-west2-a
```

- `--region`: Region of the consistency group's primary or secondary disks. If not…
- `--zone`: Zone of the consistency group's primary or secondary disks. If not specified…
