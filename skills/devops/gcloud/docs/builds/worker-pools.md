# `gcloud builds worker-pools`

Manage worker pools for Google Cloud Build. Back to [index](index.md).

### `create`  ⚠️ write

Create a worker pool for use by Google Cloud Build.

```bash
gcloud builds worker-pools create WORKER_POOL
gcloud builds worker-pools create wp1 --region=us-central1
gcloud builds worker-pools create wp1 --project=p1 --region=us-central1                 --peered-network=projects/123/global/networks/default                 --peered-network-ip-range=192.168.0.0/28 --worker-machine-type=e2-standard-2                 --worker-disk-size=64GB
```

- `--region`: Cloud region where the worker pool is created. See…
- `--peered-network`: Existing network to which workers are peered. The network is specified in…
- `--peered-network-ip-range`: An IP range for your peered network. Specify the IP range using Classless…
- `--worker-machine-type`: Compute Engine machine type for a worker pool. If unspecified, Cloud Build…
- `--worker-disk-size`: Size of the disk attached to the worker. If unspecified, Cloud Build uses a…

Flags: `--config-from-file`, `--worker-ranked-machine-series`, `--worker-release` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete a worker pool from Cloud Build.

```bash
gcloud builds worker-pools delete WORKER_POOL
gcloud builds worker-pools delete wp1 --region=us-central1
```

- `--region`: The Cloud region where the worker pool is.

### `describe`

Describe a worker pool used by Cloud Build.

```bash
gcloud builds worker-pools describe WORKER_POOL
gcloud builds worker-pools describe wp1 --region=us-central1
```

- `--region`: The Cloud region where the worker pool is.

### `list`

List all worker pools in a Google Cloud project.

```bash
gcloud builds worker-pools list
gcloud builds worker-pools list --region=us-central1
```

- `--region`: The Cloud region to list worker pools in.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a worker pool used by Cloud Build.

```bash
gcloud builds worker-pools update WORKER_POOL (--config-from-file)
gcloud builds worker-pools update wp1 --region=us-central1                 --worker-machine-type=e2-standard-2                 --worker-disk-size=64GB
```

- `--config-from-file`: File that contains updates to the configuration for the worker pool. See…
- `--region`: Cloud region where the worker pool is updated. See…
- `--worker-machine-type`: Compute Engine machine type for a worker pool. If unspecified, Cloud Build…
- `--worker-disk-size`: Size of the disk attached to the worker. If unspecified, Cloud Build uses a…

Flags: `--public-egress`, `--worker-ranked-machine-series`, `--worker-release` (+1 more: `--help`)
