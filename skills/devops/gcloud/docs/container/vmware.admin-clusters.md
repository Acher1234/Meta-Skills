# `gcloud container vmware admin-clusters`

Create and manage admin clusters in Anthos on VMware. Back to [index](index.md).

### `describe`

Describe an Anthos on VMware admin cluster.

```bash
gcloud container vmware admin-clusters describe ADMIN_CLUSTER
gcloud container vmware admin-clusters describe my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the admin_cluster. To set the `location` attribute:…

### `enroll`  ⚠️ write

Enroll an Anthos on VMware admin cluster.

```bash
gcloud container vmware admin-clusters enroll ADMIN_CLUSTER --admin-cluster-membership
gcloud container vmware admin-clusters enroll my-cluster --location=us-west1 --admin-cluster-membership=projects/my-project/locations/us-west1/memberships/my-admin-cluster-membership
```

- `--admin-cluster-membership`: ID of the admin_cluster_membership or fully qualified identifier for the…
- `--location`: Google Cloud location for the admin_cluster. To set the `location` attribute:…

Flags: `--admin-cluster-membership-location`, `--async`

### `list`

List Anthos on VMware admin clusters.

```bash
gcloud container vmware admin-clusters list
gcloud container vmware admin-clusters list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `unenroll`  ⚠️ write

Unenroll an Anthos on VMware admin cluster.

```bash
gcloud container vmware admin-clusters unenroll ADMIN_CLUSTER
gcloud container vmware admin-clusters unenroll my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the admin_cluster. To set the `location` attribute:…

Flags: `--allow-missing`, `--async`, `--ignore-errors`, `--validate-only`

### `update`  ⚠️ write

Update an Anthos on VMware admin cluster.

```bash
gcloud container vmware admin-clusters update ADMIN_CLUSTER
gcloud container vmware admin-clusters update my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the admin_cluster. To set the `location` attribute:…

Flags: `--async`, `--required-platform-version`, `--version`
