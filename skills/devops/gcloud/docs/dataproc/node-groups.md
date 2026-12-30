# `gcloud dataproc node-groups`

Manage Dataproc node groups. Back to [index](index.md).

### `describe`

Describe the node group.

```bash
gcloud dataproc node-groups describe NODE_GROUP
gcloud dataproc node-groups describe my-node-group-id --region=us-central1 --cluster=my-cluster-name
```

- `--region`: Dataproc region for the node_group. Each Dataproc region constitutes an…
- `--cluster`: The Cluster name. To set the `cluster` attribute: * provide the argument…

### `resize`  ⚠️ write

Resize the number of nodes in the node group.

```bash
gcloud dataproc node-groups resize NODE_GROUP --size
gcloud dataproc node-groups resize my-node-group-id --region=us-central1 --cluster=my-cluster-name --size=5
```

- `--size`: New size for a node group.
- `--region`: Dataproc region for the node_group. Each Dataproc region constitutes an…
- `--cluster`: The Cluster name. To set the `cluster` attribute: * provide the argument…

Flags: `--graceful-decommission-timeout`
