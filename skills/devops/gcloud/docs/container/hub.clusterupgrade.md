# `gcloud container hub clusterupgrade`

Configure the Fleet clusterupgrade feature. Back to [index](index.md).

### `create`  ⚠️ write

Create the clusterupgrade feature for a fleet within a given project.

```bash
gcloud container hub clusterupgrade create
gcloud container hub clusterupgrade create --default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING
```

- `--default-upgrade-soaking`: Note: This flag only applies to Rollout Sequencing v1, not Rollout Sequencing…

Flags: `--upgrade-selector`, `--upstream-fleet` (+1 more: `--help`)

### `describe`

Describe the clusterupgrade feature for a fleet within a given project.

```bash
gcloud container hub clusterupgrade describe
gcloud container hub clusterupgrade describe
```

Flags: `--show-linked-cluster-upgrade`

### `update`  ⚠️ write

Update the clusterupgrade feature for a fleet within a given project.

```bash
gcloud container hub clusterupgrade update
gcloud container hub clusterupgrade update --default-upgrade-soaking=DEFAULT_UPGRADE_SOAKING
```

- `--default-upgrade-soaking`: Note: This flag only applies to Rollout Sequencing v1, not Rollout Sequencing…

Flags: `--reset-upstream-fleet`, `--upgrade-selector`, `--upstream-fleet` (+2 more: `--help`)
