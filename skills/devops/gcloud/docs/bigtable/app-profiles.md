# `gcloud bigtable app-profiles`

Manage Cloud Bigtable app profiles. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Bigtable app profile.

```bash
gcloud bigtable app-profiles create APP_PROFILE
gcloud bigtable app-profiles create my-app-profile-id --instance=my-instance-id --route-any
gcloud bigtable app-profiles create my-single-cluster-app-profile --instance=my-instance-id --route-to=my-cluster-id
```

- `--instance`: Bigtable instance for the app profile. To set the `instance` attribute: *…
- `--route-any`: Use Multi Cluster Routing policy.
- `--route-to`: Cluster ID to route to using Single Cluster Routing policy.

Flags: `--data-boost`, `--data-boost-compute-billing-owner`, `--description`, `--force`, `--priority`, `--restrict-to`, `--row-affinity`, `--standard`, `--transactional-writes`, `--use-memory-layer`

### `delete`  ⚠️ write

Delete a Bigtable app profile.

```bash
gcloud bigtable app-profiles delete APP_PROFILE
gcloud bigtable app-profiles delete my-app-profile-id --instance=my-instance-id
```

- `--instance`: Bigtable instance for the app profile. To set the `instance` attribute: *…

Flags: `--force`

### `describe`

Describe an existing Bigtable app profile.

```bash
gcloud bigtable app-profiles describe APP_PROFILE
gcloud bigtable app-profiles describe my-app-profile-id --instance=my-instance-id
```

- `--instance`: Bigtable instance for the app profile. To set the `instance` attribute: *…

### `list`

List Bigtable app profiles.

```bash
gcloud bigtable app-profiles list --instance
gcloud bigtable app-profiles list --instance=my-instance-id
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Bigtable app profile.

```bash
gcloud bigtable app-profiles update APP_PROFILE
gcloud bigtable app-profiles update my-app-profile-id --instance=my-instance-id --route-any
gcloud bigtable app-profiles update my-app-profile-id --instance=my-instance-id --route-to=my-cluster-id --transactional-writes
```

- `--instance`: Bigtable instance for the app profile. To set the `instance` attribute: *…
- `--route-any`: Use Multi Cluster Routing policy.
- `--route-to`: Cluster ID to route to using Single Cluster Routing policy.
- `--transactional-writes`: Allow transactional writes with a Single Cluster Routing policy.

Flags: `--async`, `--data-boost`, `--data-boost-compute-billing-owner`, `--description`, `--force`, `--priority`, `--restrict-to`, `--row-affinity`, `--standard`, `--use-memory-layer`
