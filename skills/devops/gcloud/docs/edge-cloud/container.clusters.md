# `gcloud edge-cloud container clusters`

Manage Kubernetes Edge clusters. Back to [index](index.md).

### `create`  ⚠️ write

Create an Edge Container cluster.

```bash
gcloud edge-cloud container clusters create CLUSTER
gcloud edge-cloud container clusters create my-cluster --location=us-central1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--admin-users`, `--async`, `--cluster-ipv4-cidr`, `--container-default-runtime-class`, `--control-plane-kms-key`, `--control-plane-machine-filter`, `--control-plane-node-count`, `--control-plane-node-location`, `--control-plane-node-storage-schema`, `--control-plane-node-system-partition-size-gib`, `--control-plane-shared-deployment-policy`, `--default-max-pods-per-node`, `--enable-google-group-authentication`, `--external-lb-ipv4-address-pools`, `--fleet-project`, `--labels`, `--lro-timeout`, `--maintenance-window-end`, `--maintenance-window-recurrence`, `--maintenance-window-start` (+6 more: `--help`)

### `delete`  ⚠️ write

Delete an Edge Container cluster.

```bash
gcloud edge-cloud container clusters delete CLUSTER
gcloud edge-cloud container clusters delete my-cluster --location=us-central1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…

Flags: `--async`

### `describe`

Show details about the cluster.

```bash
gcloud edge-cloud container clusters describe CLUSTER
gcloud edge-cloud container clusters describe my-cluster --location=us-central1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…

### `get-credentials`

Get credentials of an edge-container cluster.

```bash
gcloud edge-cloud container clusters get-credentials CLUSTER
gcloud edge-cloud container clusters get-credentials my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--auth-provider-cmd-path`, `--offline-credential`

### `list`

List Edge Container clusters.

```bash
gcloud edge-cloud container clusters list
gcloud edge-cloud container clusters list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Edge Container cluster.

```bash
gcloud edge-cloud container clusters update CLUSTER
gcloud edge-cloud container clusters update my-cluster --location=us-central1 --maintenance-window-recurrence="FREQ=WEEKLY"
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--maintenance-window-recurrence`: An [RFC 5545](https://tools.ietf.org/html/rfc5545#section-3.8.5.3) recurrence…

Flags: `--async`, `--container-default-runtime-class`, `--control-plane-kms-key`, `--maintenance-window-end`, `--maintenance-window-start`, `--offline-reboot-ttl`, `--release-channel`, `--use-google-managed-key`, `--use-google-managed-zone-key`, `--zone-storage-kms-key` (+5 more: `--help`)

### `upgrade`  ⚠️ write

Upgrade an Edge Container cluster.

```bash
gcloud edge-cloud container clusters upgrade CLUSTER --schedule --version
gcloud edge-cloud container clusters upgrade my-cluster --version=1.5.1 --schedule=IMMEDIATELY
```

- `--version`: Target cluster version to upgrade to. For example: "1.5.1".
- `--schedule`: Schedule to upgrade a cluster after the request is acknowledged by Google.…
- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…
