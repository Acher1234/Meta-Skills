# `gcloud alloydb instances`

Provide commands for managing AlloyDB instances. Back to [index](index.md).

### `create`  ⚠️ write

Creates a new AlloyDB instance within a given cluster.

```bash
gcloud alloydb instances create INSTANCE --cluster --instance-type --region
gcloud alloydb instances create my-instance --cluster=my-cluster --region=us-central1 --instance-type=PRIMARY --cpu-count=4
gcloud alloydb instances create my-instance --cluster=my-cluster --region=us-central1 --instance-type=READ_POOL --read-pool-node-count=1 --cpu-count=4
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID
- `--instance-type`: Specifies instance type. _INSTANCE_TYPE_ must be one of: *PRIMARY*::: PRIMARY…
- `--cpu-count`: Whole number value indicating how many vCPUs the machine should contain. If…
- `--read-pool-node-count`: Read capacity, i.e. number of nodes in a read pool instance.

Flags: `--allocated-ip-range-override`, `--allowed-psc-projects`, `--assign-inbound-public-ip`, `--async`, `--authorized-external-networks`, `--autoscaler-cool-down-period-seconds`, `--autoscaler-max-node-count`, `--autoscaler-schedule-cron-exp`, `--autoscaler-schedule-description`, `--autoscaler-schedule-duration-seconds`, `--autoscaler-schedule-min-node-count`, `--autoscaler-schedule-time-zone`, `--autoscaler-set-schedule`, `--autoscaler-target-connections-count`, `--autoscaler-target-cpu-usage`, `--availability-type`, `--connection-pooling-client-connection-idle-timeout`, `--connection-pooling-ignore-startup-parameters`, `--connection-pooling-max-client-connections`, `--connection-pooling-max-pool-size` (+30 more: `--help`)

### `create-secondary`  ⚠️ write

Creates a new AlloyDB SECONDARY instance within a given cluster.

```bash
gcloud alloydb instances create-secondary INSTANCE --cluster --region
gcloud alloydb instances create-secondary my-instance --cluster=my-cluster --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID

Flags: `--allocated-ip-range-override`, `--allowed-psc-projects`, `--assign-inbound-public-ip`, `--async`, `--authorized-external-networks`, `--availability-type`, `--connection-pooling-client-connection-idle-timeout`, `--connection-pooling-ignore-startup-parameters`, `--connection-pooling-max-client-connections`, `--connection-pooling-max-pool-size`, `--connection-pooling-max-prepared-statements`, `--connection-pooling-min-pool-size`, `--connection-pooling-pool-mode`, `--connection-pooling-query-wait-timeout`, `--connection-pooling-server-idle-timeout`, `--connection-pooling-server-lifetime`, `--connection-pooling-stats-users`, `--database-flags`, `--enable-connection-pooling`, `--enable-psc-auto-connection-policy` (+7 more: `--help`)

### `delete`  ⚠️ write

Deletes an AlloyDB instance within a given cluster.

```bash
gcloud alloydb instances delete INSTANCE --cluster --region
gcloud alloydb instances delete my-instance --cluster=my-cluster --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID

Flags: `--async`

### `describe`

Describes an AlloyDB instance within a given cluster.

```bash
gcloud alloydb instances describe INSTANCE --cluster --region
gcloud alloydb instances describe my-instance --cluster=my-cluster --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID

Flags: `--view`

### `failover`  ⚠️ write

Failover an AlloyDB instance within a given cluster.

```bash
gcloud alloydb instances failover INSTANCE --cluster --region
gcloud alloydb instances failover my-instance --cluster=my-cluster --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID

Flags: `--async`

### `inject-fault`  ⚠️ write

Inject fault on an AlloyDB instance within a given cluster.

```bash
gcloud alloydb instances inject-fault INSTANCE --cluster --fault-type --region
gcloud alloydb instances inject-fault my-instance --cluster=my-cluster --region=us-central1 --fault-type=stop-vm
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID
- `--fault-type`: Specifies fault type. _FAULT_TYPE_ must be (only one value is supported):…

Flags: `--async`

### `list`

Lists AlloyDB instances in a given cluster.

```bash
gcloud alloydb instances list
gcloud alloydb instances list --cluster=my-cluster --region=us-central1
```

- `--region`: Regional location (e.g. asia-east1, us-east1) of CLUSTER. See the full list of…
- `--cluster`: AlloyDB cluster ID

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `restart`  ⚠️ write

Restarts an AlloyDB instance within a given cluster.

```bash
gcloud alloydb instances restart INSTANCE --cluster --region
gcloud alloydb instances restart my-instance --cluster=my-cluster --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID

Flags: `--async`, `--node-ids`

### `update`  ⚠️ write

Updates an AlloyDB instance within a given cluster.

```bash
gcloud alloydb instances update INSTANCE --cluster --region
gcloud alloydb instances update my-read-instance --cluster=my-cluster --region=us-central1 --read-pool-node-count=3
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--cluster`: AlloyDB cluster ID
- `--read-pool-node-count`: Read capacity, i.e. number of nodes in a read pool instance.

Flags: `--activation-policy`, `--allowed-psc-projects`, `--assign-inbound-public-ip`, `--async`, `--authorized-external-networks`, `--autoscaler-cool-down-period-seconds`, `--autoscaler-delete-schedule`, `--autoscaler-disable-schedule`, `--autoscaler-enable-schedule`, `--autoscaler-max-node-count`, `--autoscaler-schedule-cron-exp`, `--autoscaler-schedule-description`, `--autoscaler-schedule-duration-seconds`, `--autoscaler-schedule-min-node-count`, `--autoscaler-schedule-time-zone`, `--autoscaler-set-schedule`, `--autoscaler-target-connections-count`, `--autoscaler-target-cpu-usage`, `--availability-type`, `--connection-pooling-client-connection-idle-timeout` (+38 more: `--help`)
