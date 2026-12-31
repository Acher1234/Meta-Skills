# `gcloud container fleet memberships`

Manage memberships of all your GKE and other Kubernetes clusters with fleets. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a membership.

```bash
gcloud container fleet memberships delete MEMBERSHIP
gcloud container fleet memberships list
gcloud container fleet memberships delete MEMBERSHIP_NAME
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a membership.

```bash
gcloud container fleet memberships describe MEMBERSHIP
gcloud container fleet memberships list
gcloud container fleet memberships describe MEMBERSHIP
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

### `generate-gateway-rbac`  ⚠️ write

Generate RBAC policy files for connected clusters by the user.

```bash
gcloud container fleet memberships generate-gateway-rbac (--anthos-support \| --groups \| --users)
```

- `--anthos-support`: If specified, this command will generate RBAC policy file for anthos support.
- `--groups`: Group email address or third-party IAM group principal.
- `--users`: User's email address, service account email address, or third-party IAM…

Flags: `--apply`, `--context`, `--kubeconfig`, `--membership`, `--rbac-output-file`, `--revoke`, `--role`

### `get-credentials`

Fetch credentials for a fleet-registered cluster to be used in Connect Gateway.

```bash
gcloud container fleet memberships get-credentials MEMBERSHIP_NAME
```

- `--location`: The location of the membership resource, e.g. `us-central1`. If not specified,…

### `list`

List memberships.

```bash
gcloud container fleet memberships list
gcloud container fleet memberships list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `register`  ⚠️ write

Register a cluster with a fleet.

```bash
gcloud container fleet memberships register MEMBERSHIP_NAME (--gke-cluster \| --gke-uri)
```

- `--gke-cluster`: The location/name of the GKE cluster. The location can be a zone or a region…
- `--gke-uri`: The URI of a GKE cluster that you want to register to Hub; for example,…
- `--location`: The location for the membership resource, e.g. `us-central1`. If not…

Flags: `--context`, `--enable-workload-identity`, `--has-private-issuer`, `--install-connect-agent`, `--internal-ip`, `--kubeconfig`, `--manifest-output-file`, `--proxy`, `--public-issuer-url`, `--read-only`, `--service-account-key-file`

### `unregister`  ⚠️ write

Unregister a cluster from a fleet.

```bash
gcloud container fleet memberships unregister MEMBERSHIP_NAME (--gke-cluster \| --gke-uri)
```

- `--gke-cluster`: The location/name of the GKE cluster. The location can be a zone or a region…
- `--gke-uri`: The URI of a GKE cluster that you want to register to Hub; for example,…
- `--location`: The location of the membership resource, e.g. `us-central1`. If not specified,…

Flags: `--context`, `--kubeconfig`, `--uninstall-connect-agent`

### `update`  ⚠️ write

Update a membership.

```bash
gcloud container fleet memberships update MEMBERSHIP
gcloud container fleet memberships list
gcloud container fleet memberships update MEMBERSHIP_ID
```

- `--location`: The location name. To set the `location` attribute: * provide the argument…

Flags: `--async` (+3 more: `--help`)
