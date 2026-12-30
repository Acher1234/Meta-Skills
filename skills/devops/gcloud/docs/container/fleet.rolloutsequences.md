# `gcloud container fleet rolloutsequences`

Create and manage rollout sequences. Back to [index](index.md).

### `create`  ⚠️ write

Create a rollout sequence resource.

```bash
gcloud container fleet rolloutsequences create ROLLOUTSEQUENCE --stage-config
gcloud container fleet rolloutsequences create ROLLOUTSEQUENCE --stage-config=path/to/config.yaml
```

- `--stage-config`: Path to the YAML file containing the stage configurations. The YAML file…

Flags: `--async`, `--auto-rollout-scope`, `--display-name`, `--ignored-clusters-selector`, `--labels`

### `delete`  ⚠️ write

Delete a rollout sequence resource.

```bash
gcloud container fleet rolloutsequences delete ROLLOUTSEQUENCE
gcloud container fleet rolloutsequences delete ROLLOUTSEQUENCE
```

Flags: `--async`

### `describe`

Describe a rollout sequence.

```bash
gcloud container fleet rolloutsequences describe ROLLOUTSEQUENCE
gcloud container fleet rolloutsequences describe my-rollout-sequence
```

### `list`

List all rollout sequences.

```bash
gcloud container fleet rolloutsequences list
gcloud container fleet rolloutsequences list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a rollout sequence resource.

```bash
gcloud container fleet rolloutsequences update ROLLOUTSEQUENCE
gcloud container fleet rolloutsequences update ROLLOUT_SEQUENCE_NAME --stage-config=path/to/config.yaml --display-name=my-display-name"
```

- `--stage-config`: Path to the YAML file containing the stage configurations. The YAML file…
- `--display-name`: Display name of the rollout sequence.

Flags: `--async`, `--auto-rollout-scope`, `--ignored-clusters-selector`, `--labels` (+1 more: `--help`)

### `upgrade`  ⚠️ write

Upgrade the clusters in a rollout sequence resource.

```bash
gcloud container fleet rolloutsequences upgrade ROLLOUTSEQUENCE (--control-plane-version \| --node-version)
```

- `--control-plane-version`: The GKE cluster version to upgrade the control plane to.
- `--node-version`: The GKE version to upgrade the nodes to.

Flags: `--async`, `--force`, `--ignore-cluster-disruption-budgets`, `--ignore-maintenance-policies`, `--patch-only`, `--prioritized`, `--soak-duration-override-all-stages`, `--soak-duration-overrides-per-stage`
