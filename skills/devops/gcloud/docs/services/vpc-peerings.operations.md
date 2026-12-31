# `gcloud services vpc-peerings operations`

Manage VPC Peering operations. Back to [index](index.md).

### `describe`

Describes an operation resource for a given operation name.

```bash
gcloud services vpc-peerings operations describe --name
```

- `--name`: The name of operation to describe

### `wait`

Waits for an operation to complete for a given operation name.

```bash
gcloud services vpc-peerings operations wait --name
```

- `--name`: The name of operation to wait
