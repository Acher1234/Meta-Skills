# `gcloud bigtable memory-layers`

Manage Cloud Bigtable memory layers. Back to [index](index.md).

### `describe`

Describe a Bigtable memory layer.

```bash
gcloud bigtable memory-layers describe CLUSTER
gcloud bigtable memory-layers describe my-cluster-id --instance=my-instance-id
```

- `--instance`: Bigtable instance for the cluster. To set the `instance` attribute: * provide…

### `list`

List Bigtable memory layers.

```bash
gcloud bigtable memory-layers list
gcloud bigtable memory-layers list --instance=INSTANCE_NAME
gcloud bigtable memory-layers list --instance=INSTANCE_NAME --cluster=CLUSTER_NAME
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…
- `--cluster`: ID of the cluster or fully qualified identifier for the cluster. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Bigtable memory layer.

```bash
gcloud bigtable memory-layers update CLUSTER (--disable \| --enable)
gcloud bigtable memory-layers update my-cluster-id --instance=my-instance-id --enable
gcloud bigtable memory-layers update my-cluster-id --instance=my-instance-id --disable
```

- `--enable`: Enable the memory layer for the cluster.
- `--disable`: Disable the memory layer for the cluster.
- `--instance`: Bigtable instance for the cluster. To set the `instance` attribute: * provide…

Flags: `--async`
