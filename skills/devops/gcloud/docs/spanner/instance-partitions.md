# `gcloud spanner instance-partitions`

Manage Spanner instance partitions. Back to [index](index.md).

### `create`  ⚠️ write

Create a Spanner instance partition.

```bash
gcloud spanner instance-partitions create INSTANCE_PARTITION --config --description
gcloud spanner instance-partitions create my-instance-partition-id --instance=my-instance-id --config=regional-us-east1 --description=my-instance-display-name --nodes=3
```

- `--config`: Instance configuration defines the geographic placement and replication used…
- `--description`: Description of the instance partition.
- `--instance`: The Cloud Spanner instance for the instance partition. To set the `instance`…
- `--nodes`: Number of nodes for the instance partition.

Flags: `--async`, `--autoscaling-high-priority-cpu-target`, `--autoscaling-max-nodes`, `--autoscaling-max-processing-units`, `--autoscaling-min-nodes`, `--autoscaling-min-processing-units`, `--autoscaling-storage-target`, `--autoscaling-total-cpu-target`, `--processing-units`

### `delete`  ⚠️ write

Delete a Spanner instance partition. You can't delete the default instance partition using this command.

```bash
gcloud spanner instance-partitions delete INSTANCE_PARTITION
gcloud spanner instance-partitions delete my-instance-partition-id --instance=my-instance-id
```

- `--instance`: The Cloud Spanner instance for the instance partition. To set the `instance`…

### `describe`

Describe a Spanner instance partition.

```bash
gcloud spanner instance-partitions describe INSTANCE_PARTITION
gcloud spanner instance-partitions describe my-instance-partition-id --instance=my-instance-id
```

- `--instance`: The Cloud Spanner instance for the instance partition. To set the `instance`…

### `list`

List the Spanner instance partitions contained within the given instance.

```bash
gcloud spanner instance-partitions list
gcloud spanner instance-partitions list --instance=my-instance-id
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Spanner instance partition. You can't update the default instance partition using this command.

```bash
gcloud spanner instance-partitions update INSTANCE_PARTITION
gcloud spanner instance-partitions update my-instance-partition-id --instance=my-instance-id --description=my-new-display-name
gcloud spanner instance-partitions update my-instance-partition-id --instance=my-instance-id --nodes=1
```

- `--instance`: The Cloud Spanner instance for the instance partition. To set the `instance`…
- `--description`: Description of the instance partition.
- `--nodes`: Number of nodes for the instance partition.

Flags: `--async`, `--autoscaling-high-priority-cpu-target`, `--autoscaling-max-nodes`, `--autoscaling-max-processing-units`, `--autoscaling-min-nodes`, `--autoscaling-min-processing-units`, `--autoscaling-storage-target`, `--autoscaling-total-cpu-target`, `--processing-units`
