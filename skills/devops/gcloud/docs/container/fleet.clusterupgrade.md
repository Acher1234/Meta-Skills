# `gcloud container fleet clusterupgrade`

Configure the Fleet clusterupgrade feature. Back to [index](index.md).

### `create`  ⚠️ write

Create the clusterupgrade feature for a fleet within a given project.

```bash
gcloud container fleet clusterupgrade create
gcloud container fleet clusterupgrade create --default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING
```

- `--default-upgrade-soaking`: Note: This flag only applies to Rollout Sequencing v1, not Rollout Sequencing…

Flags: `--upgrade-selector`, `--upstream-fleet` (+1 more: `--help`)

### `describe`

Describe the clusterupgrade feature for a fleet within a given project.

```bash
gcloud container fleet clusterupgrade describe
gcloud container fleet clusterupgrade describe
```

Flags: `--show-linked-cluster-upgrade`

### `update`  ⚠️ write

Update the clusterupgrade feature for a fleet within a given project.

```bash
gcloud container fleet clusterupgrade update
gcloud container fleet clusterupgrade update --default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING
```

- `--default-upgrade-soaking`: Note: This flag only applies to Rollout Sequencing v1, not Rollout Sequencing…

Flags: `--reset-upstream-fleet`, `--upgrade-selector`, `--upstream-fleet` (+2 more: `--help`)
