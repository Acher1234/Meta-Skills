# `gcloud redis clusters`

Manage Memorystore for Redis Cluster instances. Back to [index](index.md).

### `add-cluster-endpoints`  ⚠️ write

Add more cluster endpoints.

```bash
gcloud redis clusters add-cluster-endpoints CLUSTER --cluster-endpoint
gcloud redis clusters add-cluster-endpoints my-redis-cluster add-cluster-endpoints --cluster-endpoint='["psc-connection":[{"psc-connection-id":"$ID","address":"$IP","network":"projects/$PROJECT/global/networks/$NETWORK","forwarding-rule":"projects/$PROJECT/regions/us-east1/forwardingRules/$FR_NAME","service-attachment":"projects/$PROJECT/regions/$REGION/serviceAttachments/$SA_NAME"},{$ADDITIONAL_PSC_CONNECTION}]]' --cluster_endpoint=$ADDITIONAL_CLUSTER_ENDPOINT
```

- `--cluster-endpoint`: Required, Resource details of a redis cluster endpoint. *psc-connection*:::…
- `--region`: The name of the Redis region of the cluster. Overrides the default…

Flags: `--async`

### `create`  ⚠️ write

Create a new Memorystore for Redis Cluster instance.

```bash
gcloud redis clusters create CLUSTER
gcloud redis clusters create my-redis-cluster --region=us-central1 --shard-count=3 --network=projects/NETWORK_PROJECT_ID/global/networks/default
```

- `--zone`: The zone used to allocate the cluster nodes. Applicable only if the…
- `--region`: The name of the Redis region of the cluster. Overrides the default…
- `--shard-count`: The shard count of the cluster.
- `--network`: The network used to create your instance. It must use the format:…

Flags: `--acl-policy`, `--aof-append-fsync`, `--async`, `--auth-mode`, `--automated-backup-mode`, `--automated-backup-start-time`, `--automated-backup-ttl`, `--cross-cluster-replication-role`, `--deletion-protection`, `--import-gcs-object-uris`, `--import-managed-backup`, `--kms-key`, `--labels`, `--maintenance-window-day`, `--maintenance-window-hour`, `--node-type`, `--persistence-mode`, `--primary-cluster`, `--rdb-snapshot-period`, `--rdb-snapshot-start-time` (+7 more: `--help`)

### `create-backup`  ⚠️ write

Create a backup of a Redis cluster.

```bash
gcloud redis clusters create-backup CLUSTER
```

- `--region`: The name of the Redis region of the cluster. Overrides the default…

Flags: `--async`, `--backup-id`, `--ttl`

### `create-token-auth-user`  ⚠️ write

Create a token auth user for a Redis cluster.

```bash
gcloud redis clusters create-token-auth-user CLUSTER
gcloud redis clusters create-token-auth-user my-cluster --token-auth-user=my-user --region=us-central1
```

- `--region`: The name of the Redis region of the cluster. Overrides the default…
- `--token-auth-user`: The name of the token auth user to be created.

Flags: `--async`

### `delete`  ⚠️ write

Delete a Memorystore for Redis Cluster instance.

```bash
gcloud redis clusters delete CLUSTER
gcloud redis clusters delete my-redis-cluster
```

- `--region`: The name of the Redis region of the cluster. Overrides the default…

Flags: `--async`

### `describe`

Show metadata for a Memorystore for Redis Cluster instance.

```bash
gcloud redis clusters describe CLUSTER
gcloud redis clusters describe my-redis-cluster
```

- `--region`: The name of the Redis region of the cluster. Overrides the default…

### `detach`  ⚠️ write

Detach a secondary cluster.

```bash
gcloud redis clusters detach CLUSTER
gcloud redis clusters detach my-secondary-cluster --region=us-central1
```

- `--region`: The name of the Redis region of the cluster. Overrides the default…

Flags: `--async`

### `detach-secondaries`  ⚠️ write

Detach one or more secondary clusters from the primary cluster.

```bash
gcloud redis clusters detach-secondaries CLUSTER --clusters-to-detach
gcloud redis clusters detach-secondaries my-primary-cluster --region=us-central1 --clusters-to-detach=projects/my-project/locations/us-east1/clusters/my-secondary-cluster1,projects/my-project/locations/asia-east1/clusters/my-secondary-cluster2
```

- `--clusters-to-detach`: Comma separated list of secondary clusters to detach from the primary cluster.…
- `--region`: The name of the Redis region of the cluster. Overrides the default…

Flags: `--async`

### `get-cluster-certificate-authority`

Get the certificate authority information for a Memorystore for Redis Cluster instance.

```bash
gcloud redis clusters get-cluster-certificate-authority CLUSTER
gcloud redis clusters get-cluster-certificate-authority my-redis-cluster
```

- `--region`: The name of the Redis region of the cluster. Overrides the default…

### `get-shared-regional-certificate-authority`

Get the shared regional certificate authority certificates for Memorystore for Redis Cluster.

```bash
gcloud redis clusters get-shared-regional-certificate-authority
gcloud redis clusters get-shared-regional-certificate-authority
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

### `list`

List Memorystore for Redis Cluster instances.

```bash
gcloud redis clusters list
gcloud redis clusters list --limit=5
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `remove-cluster-endpoints`  ⚠️ write

Remove existing Memorystore cluster endpoints.

```bash
gcloud redis clusters remove-cluster-endpoints CLUSTER --cluster-endpoint
gcloud redis clusters remove-cluster-endpoints my-redis-cluster remove-cluster-endpoints --cluster-endpoint='["psc-connection":[{"psc-connection-id":"$PSC_CONNECTION_ID"},{$ADDITIONAL_PSC_CONNECTION}]]' --cluster_endpoint=$ADDITIONAL_CLUSTER_ENDPOINT
```

- `--cluster-endpoint`: Required, Resource details of a redis cluster endpoint. *psc-connection*:::…
- `--region`: The name of the Redis region of the cluster. Overrides the default…

Flags: `--async`

### `reschedule-maintenance`  ⚠️ write

Reschedule maintenance window for a Memorystore for Redis Cluster instance.

```bash
gcloud redis clusters reschedule-maintenance CLUSTER --reschedule-type
gcloud redis clusters reschedule-maintenance my-redis-cluster --region=us-central1 --reschedule-type=IMMEDIATE
```

- `--reschedule-type`: Reschedule type to use for the reschedule maintenance window.…
- `--region`: The name of the Redis region of the cluster. Overrides the default…

Flags: `--async`, `--schedule-time`

### `switchover`  ⚠️ write

Switchover to a secondary cluster.

```bash
gcloud redis clusters switchover CLUSTER
gcloud redis clusters switchover my-secondary-cluster --region=us-central1
```

- `--region`: The name of the Redis region of the cluster. Overrides the default…

Flags: `--async`

### `update`  ⚠️ write

Update Memorystore Cluster for Redis instance.

```bash
gcloud redis clusters update CLUSTER
gcloud redis clusters update my-redis-cluster --shard-count=5 --replica-count=2
```

- `--region`: The name of the Redis region of the cluster. Overrides the default…
- `--shard-count`: The shard count of the cluster.
- `--replica-count`: The replica count of each shard.

Flags: `--acl-policy`, `--aof-append-fsync`, `--async`, `--auth-mode`, `--automated-backup-mode`, `--automated-backup-start-time`, `--automated-backup-ttl`, `--deletion-protection`, `--maintenance-version`, `--maintenance-window-any`, `--maintenance-window-day`, `--maintenance-window-hour`, `--node-type`, `--persistence-mode`, `--rdb-snapshot-period`, `--rdb-snapshot-start-time`, `--rotate-server-certificate`, `--simulate-maintenance-event` (+5 more: `--help`)
