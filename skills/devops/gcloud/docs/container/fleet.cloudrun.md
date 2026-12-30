# `gcloud container fleet cloudrun`

Manage the CloudRun feature. Back to [index](index.md).

### `apply`  ⚠️ write

Deploy or update the CloudRun feature.

```bash
gcloud container fleet cloudrun apply (--gke-cluster \| --gke-uri)
gcloud container fleet cloudrun apply --kubeconfig=/path/to/kubeconfig  --config=/path/to/cloud-run-cr.yaml
```

- `--gke-cluster`: The location/name of the GKE cluster. The location can be a zone or a region…
- `--gke-uri`: The URI of a GKE cluster that you want to register to Hub; for example,…
- `--kubeconfig`: The kubeconfig file containing an entry for the cluster. Defaults to…
- `--config`: The path to CloudRun custom resource config file.

Flags: `--context`

### `describe`

Describe the status of the CloudRun feature.

```bash
gcloud container fleet cloudrun describe
```

### `disable`  ⚠️ write

Disable the CloudRun feature.

```bash
gcloud container fleet cloudrun disable
```

Flags: `--force`

### `enable`  ⚠️ write

Enable the CloudRun feature.

```bash
gcloud container fleet cloudrun enable
```
