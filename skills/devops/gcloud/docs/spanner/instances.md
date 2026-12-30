# `gcloud spanner instances`

Manage Cloud Spanner instances. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to a Cloud Spanner instance.

```bash
gcloud spanner instances add-iam-policy-binding [INSTANCE] --member --role
gcloud spanner instances add-iam-policy-binding my-instance --member='user:test-user@gmail.com' --role='roles/editor'
gcloud spanner instances add-iam-policy-binding my-instance --member='user:test-user@gmail.com' --role='roles/spanner.admin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--condition`: A condition to include in the binding. When the condition is explicitly…

Flags: `--condition-from-file`

### `create`  ⚠️ write

Create a Cloud Spanner instance.

```bash
gcloud spanner instances create INSTANCE --config --description
gcloud spanner instances create my-instance-id --config=regional-us-east1 --description=my-instance-display-name --nodes=3
```

- `--config`: Instance configuration defines the geographic placement and replication of the…
- `--description`: Description of the instance.
- `--nodes`: Number of nodes for the instance.

Flags: `--asymmetric-autoscaling-option`, `--async`, `--autoscaling-high-priority-cpu-target`, `--autoscaling-max-nodes`, `--autoscaling-max-processing-units`, `--autoscaling-min-nodes`, `--autoscaling-min-processing-units`, `--autoscaling-storage-target`, `--autoscaling-total-cpu-target`, `--default-backup-schedule-type`, `--disable-downscaling`, `--edition`, `--expire-behavior`, `--instance-type`, `--labels`, `--processing-units`

### `delete`  ⚠️ write

Delete a Cloud Spanner instance.

```bash
gcloud spanner instances delete INSTANCE
gcloud spanner instances delete my-instance-id
```

### `describe`

Describe a Cloud Spanner instance.

```bash
gcloud spanner instances describe INSTANCE
gcloud spanner instances describe my-instance-id
```

### `get-iam-policy`

Get the IAM policy for a Cloud Spanner instance.

```bash
gcloud spanner instances get-iam-policy [INSTANCE]
gcloud spanner instances get-iam-policy my-instance
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `get-locations`

Get the location of every replica in a Cloud Spanner instance.

```bash
gcloud spanner instances get-locations INSTANCE
gcloud spanner instances get-locations my-instance-id
```

Flags: `--verbose`

### `list`

List the Cloud Spanner instances in this project.

```bash
gcloud spanner instances list
gcloud spanner instances list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `move`  ⚠️ write

Move the Cloud Spanner instance to the specified instance configuration.

```bash
gcloud spanner instances move INSTANCE --target-config
gcloud spanner instances move my-instance-id
```

- `--target-config`: Target Instance configuration to move the instances.

Flags: `--target-database-move-configs`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding of a Cloud Spanner instance.

```bash
gcloud spanner instances remove-iam-policy-binding [INSTANCE] --member --role
gcloud spanner instances remove-iam-policy-binding my-instance --member='user:test-user@gmail.com' --role='roles/editor'
gcloud spanner instances remove-iam-policy-binding my-instance --member='user:test-user@gmail.com' --role='roles/spanner.admin' --condition='expression=request.time < timestamp("2019-01-01T00:00:00Z"),title=expires_end_of_2018,description=Expires at midnight on 2018-12-31'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--condition`: The condition of the binding that you want to remove. When the condition is…

Flags: `--all`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Cloud Spanner instance.

```bash
gcloud spanner instances set-iam-policy [INSTANCE] POLICY_FILE
gcloud spanner instances set-iam-policy example-instance policy.json
```

### `update`  ⚠️ write

Update a Cloud Spanner instance.

```bash
gcloud spanner instances update INSTANCE
gcloud spanner instances update my-instance-id --description=my-new-display-name
gcloud spanner instances update my-instance-id --nodes=1
```

- `--description`: Description of the instance.
- `--nodes`: Number of nodes for the instance.

Flags: `--asymmetric-autoscaling-option`, `--async`, `--autoscaling-high-priority-cpu-target`, `--autoscaling-max-nodes`, `--autoscaling-max-processing-units`, `--autoscaling-min-nodes`, `--autoscaling-min-processing-units`, `--autoscaling-storage-target`, `--autoscaling-total-cpu-target`, `--default-backup-schedule-type`, `--disable-downscaling`, `--edition`, `--expire-behavior`, `--instance-type`, `--processing-units` (+4 more: `--help`)
