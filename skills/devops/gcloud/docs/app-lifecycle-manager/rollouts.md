# `gcloud app-lifecycle-manager rollouts`

Manage App Lifecycle Manager rollouts. Back to [index](index.md).

### `create`  ⚠️ write

Create a rollout.

```bash
gcloud app-lifecycle-manager rollouts create ROLLOUT
gcloud app-lifecycle-manager rollouts create my-rollout --location=us-central1 --release=my-release --rollout-kind=my-rollout-kind
gcloud app-lifecycle-manager rollouts create my-rollout --location=us-central1 --release=my-release --rollout-kind=my-rollout-kind --unit-filter="unit.labels['env'] == 'prod'"
```

- `--location`: For resources [release, rollout, rollout-kind], provides fallback value for…
- `--release`: ID of the release or fully qualified identifier for the release. To set the…
- `--rollout-kind`: ID of the rolloutKindId or fully qualified identifier for the rolloutKindId.…
- `--unit-filter`: Filter, in Common Expression Language (CEL) format, that selects the eligible…

Flags: `--control-action`, `--labels`, `--retry-failed-operations`, `--rollout-orchestration-strategy`

### `delete`  ⚠️ write

Delete a rollout.

```bash
gcloud app-lifecycle-manager rollouts delete ROLLOUT
gcloud app-lifecycle-manager rollouts delete my-rollout --location=us-central1
gcloud app-lifecycle-manager rollouts delete my-rollout --location=us-central1 --quiet
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `rollout`…

### `describe`

Describe a rollout.

```bash
gcloud app-lifecycle-manager rollouts describe ROLLOUT
gcloud app-lifecycle-manager rollouts describe my-rollout --location=us-central1
gcloud app-lifecycle-manager rollouts describe my-rollout --location=us-central1 --format="yaml(release,state)"
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `rollout`…

### `list`

List rollouts.

```bash
gcloud app-lifecycle-manager rollouts list
gcloud app-lifecycle-manager rollouts list --location=us-central1
gcloud app-lifecycle-manager rollouts list --filter="labels.env=prod" --format="value(name)"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a rollout.

```bash
gcloud app-lifecycle-manager rollouts update ROLLOUT
gcloud app-lifecycle-manager rollouts update my-rollout --location=us-central1 --control-action=pause
gcloud app-lifecycle-manager rollouts update my-rollout --location=us-central1 --control-action=run --no-retry-failed-operations
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `rollout`…
- `--control-action`: Action to perform on the rollout. If no action is set, the rollout runs until…

Flags: `--labels`, `--retry-failed-operations`, `--rollout-orchestration-strategy`, `--unit-filter` (+4 more: `--help`)
