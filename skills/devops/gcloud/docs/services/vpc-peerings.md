# `gcloud services vpc-peerings`

VPC Peerings to various services. Back to [index](index.md).

### `connect`  ⚠️ write

Connect to a service via VPC peering for a project network.

```bash
gcloud services vpc-peerings connect --network --ranges
gcloud services vpc-peerings connect --network=my-network --service=your-service --ranges=google-range-1,google-range-2
gcloud services vpc-peerings connect --network=my-network --service=your-service --ranges=google-range-1,google-range-2 --async
```

- `--network`: The network in the current project to be peered with the service
- `--ranges`: The names of IP CIDR ranges for service to use.
- `--service`: The service to connect to
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `delete`  ⚠️ write

Delete a private service connection to a service for a project network.

```bash
gcloud services vpc-peerings delete --network
gcloud services vpc-peerings delete --network=my-network --service=your-service
gcloud services vpc-peerings delete --network=my-network --service=your-service --async
```

- `--network`: The network in the current project which is peered with the service
- `--service`: The service to connect to
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `disable-vpc-service-controls`  ⚠️ write

Disable VPC Service Controls for the peering connection.

```bash
gcloud services vpc-peerings disable-vpc-service-controls --network
gcloud services vpc-peerings disable-vpc-service-controls --network=my-network --service=your-service
gcloud services vpc-peerings disable-vpc-service-controls --network=my-network --service=your-service --async
```

- `--network`: The network in the current project that is peered with the service.
- `--service`: The service to enable VPC service controls for.
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `enable-vpc-service-controls`  ⚠️ write

Enable VPC Service Controls for the peering connection.

```bash
gcloud services vpc-peerings enable-vpc-service-controls --network
gcloud services vpc-peerings enable-vpc-service-controls --network=my-network --service=your-service
gcloud services vpc-peerings enable-vpc-service-controls --network=my-network --service=your-service --async
```

- `--network`: The network in the current project that is peered with the service.
- `--service`: The service to enable VPC service controls for.
- `--async`: Return immediately, without waiting for the operation in progress to complete.

### `get-vpc-service-controls`

Get VPC state of Service Controls for the peering connection.

```bash
gcloud services vpc-peerings get-vpc-service-controls --network
gcloud services vpc-peerings get-vpc-service-controls --network=my-network --service=your-service
```

- `--network`: The network in the current project that is peered with the service.
- `--service`: The service to get VPC service controls for.

### `list`

List connections to a service via VPC peering for a project network.

```bash
gcloud services vpc-peerings list --network
gcloud services vpc-peerings list --network=my-network --service=your-service
gcloud services vpc-peerings list --network=my-network
```

- `--network`: The network in the current project to list connections with the service
- `--service`: The service to list connections

### `update`  ⚠️ write

Update a private service connection to a service for a project network.

```bash
gcloud services vpc-peerings update --network
gcloud services vpc-peerings update --network=my-network --service=your-service --ranges=google-range-1,google-range-2
gcloud services vpc-peerings update --network=my-network --service=your-service --ranges=google-range-1,google-range-2 --async
```

- `--network`: The network in the current project to be peered with the service
- `--service`: The service to connect to
- `--ranges`: The names of IP CIDR ranges for service to use.
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--force`
