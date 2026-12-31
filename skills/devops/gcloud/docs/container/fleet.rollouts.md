# `gcloud container fleet rollouts`

Manage rollouts. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a rollout.

```bash
gcloud container fleet rollouts cancel ROLLOUT
gcloud container fleet rollouts cancel ROLLOUT
```

Flags: `--async`

### `delete`  ⚠️ write

Delete a rollout resource.

```bash
gcloud container fleet rollouts delete ROLLOUT
gcloud container fleet rollouts delete ROLLOUT
```

Flags: `--async`

### `describe`

Describe a fleet rollout.

```bash
gcloud container fleet rollouts describe ROLLOUT
gcloud container fleet rollouts describe my-rollout
```

### `force-complete-stage`  ⚠️ write

Force-complete a rollout stage.

```bash
gcloud container fleet rollouts force-complete-stage ROLLOUT --stage
gcloud container fleet rollouts force-complete-stage ROLLOUT --stage=1
```

- `--stage`: The number of the rollout stage to force-complete. The stage must be the…

Flags: `--async`

### `list`

List all fleet rollouts.

```bash
gcloud container fleet rollouts list
gcloud container fleet rollouts list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `pause`  ⚠️ write

Pause a rollout resource.

```bash
gcloud container fleet rollouts pause ROLLOUT
gcloud container fleet rollouts pause ROLLOUT
```

Flags: `--async`

### `resume`  ⚠️ write

Resume a rollout resource.

```bash
gcloud container fleet rollouts resume ROLLOUT
gcloud container fleet rollouts resume ROLLOUT
```

Flags: `--async`, `--schedule-offset`, `--validate-only`
