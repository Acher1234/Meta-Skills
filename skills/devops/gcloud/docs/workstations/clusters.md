# `gcloud workstations clusters`

Manage Cloud Workstations cluster resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a workstation cluster.

```bash
gcloud workstations clusters create CLUSTER
gcloud workstations clusters create my-cluster --region=us-central1
gcloud workstations clusters create my-private-cluster --region=us-central1 --enable-private-endpoint --network='my-network' --subnetwork='my-subnetwork'
```

- `--region`: The name of the region of the cluster. To set the `region` attribute: *…
- `--enable-private-endpoint`: Default is false. If specified, the cluster will be assigned an internal IP…
- `--network`: Fully specified network path for instances created in this cluster.
- `--subnetwork`: Fully specified subnetwork path for instances created in this cluster.

Flags: `--async`, `--console-base-url`, `--domain`, `--enable-http2`, `--endpoint-mode`, `--labels`, `--tags`, `--workstation-authorization-url`, `--workstation-launch-url`

### `delete`  ⚠️ write

Delete a workstation cluster.

```bash
gcloud workstations clusters delete CLUSTER
gcloud workstations clusters delete WORKSTATION
```

- `--region`: The name of the region of the cluster. To set the `region` attribute: *…

Flags: `--async`, `--endpoint-mode`

### `describe`

Describe a cluster.

```bash
gcloud workstations clusters describe CLUSTER
gcloud workstations clusters describe CLUSTER
```

- `--region`: The name of the region of the cluster. To set the `region` attribute: *…

Flags: `--endpoint-mode`

### `list`

List workstation clusters.

```bash
gcloud workstations clusters list
gcloud workstations clusters list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a workstation cluster.

```bash
gcloud workstations clusters update CLUSTER
gcloud workstations clusters update my-cluster --region=us-central1 --display-name='My New Cluster Name'
```

- `--region`: The name of the region of the cluster. To set the `region` attribute: *…
- `--display-name`: Human-readable name for this workstation cluster.

Flags: `--async`, `--console-base-url`, `--enable-http2`, `--endpoint-mode`, `--workstation-authorization-url`, `--workstation-launch-url` (+3 more: `--help`)
