# `gcloud app-lifecycle-manager rollout-kinds`

Manage App Lifecycle Manager rollout kinds. Back to [index](index.md).

### `create`  ⚠️ write

Create a rollout kind.

```bash
gcloud app-lifecycle-manager rollout-kinds create ROLLOUT_KIND --unit-kind
gcloud app-lifecycle-manager rollout-kinds create my-rollout-kind --location=us-central1 --unit-kind=my-unit-kind
gcloud app-lifecycle-manager rollout-kinds create my-rollout-kind --location=us-central1 --unit-kind=my-unit-kind --rollout-orchestration-strategy=Google.Cloud.Simple.OneLocationAtATime --update-unit-kind-strategy=never --labels=env=prod
```

- `--unit-kind`: ID of the unitKind or fully qualified identifier for the unitKind. To set the…
- `--location`: For resources [rollout_kind, unit-kind], provides fallback value for resource…
- `--rollout-orchestration-strategy`: Strategy to use for executing rollouts. Supported values are…
- `--update-unit-kind-strategy`: Strategy for updating the unit kind. By default, the unit kind is updated when…
- `--labels`: Labels on the resource, which can be used for categorization, similar to…

Flags: `--error-budget-allowed-count`, `--error-budget-allowed-percentage`, `--unit-filter`

### `delete`  ⚠️ write

Delete a rollout kind.

```bash
gcloud app-lifecycle-manager rollout-kinds delete ROLLOUT_KIND
gcloud app-lifecycle-manager rollout-kinds delete my-rollout-kind --location=us-central1
gcloud app-lifecycle-manager rollout-kinds delete my-rollout-kind --location=us-central1 --quiet
```

- `--location`: Location ID To set the `location` attribute: * provide the argument…

### `describe`

Describe a rollout kind.

```bash
gcloud app-lifecycle-manager rollout-kinds describe ROLLOUT_KIND
gcloud app-lifecycle-manager rollout-kinds describe my-rollout-kind --location=us-central1
gcloud app-lifecycle-manager rollout-kinds describe my-rollout-kind --location=us-central1 --format="yaml(unitKind,rolloutOrchestrationStrategy)"
```

- `--location`: Location ID To set the `location` attribute: * provide the argument…

### `list`

List rollout kinds.

```bash
gcloud app-lifecycle-manager rollout-kinds list
gcloud app-lifecycle-manager rollout-kinds list --location=us-central1
gcloud app-lifecycle-manager rollout-kinds list --filter="labels.env=prod" --format="value(name)"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a rollout kind.

```bash
gcloud app-lifecycle-manager rollout-kinds update ROLLOUT_KIND
gcloud app-lifecycle-manager rollout-kinds update my-rollout-kind --location=us-central1 --rollout-orchestration-strategy=Google.Cloud.Simple.AllAtOnce
gcloud app-lifecycle-manager rollout-kinds update my-rollout-kind --location=us-central1 --error-budget-allowed-percentage=10 --update-labels=env=prod
```

- `--location`: Location ID To set the `location` attribute: * provide the argument…
- `--rollout-orchestration-strategy`: Strategy to use for executing rollouts. Supported values are…
- `--error-budget-allowed-percentage`: Maximum percentage of units allowed to fail in a location without pausing the…
- `--update-labels`: Update labels value or add key value pair. Labels on the resource, which can…

Flags: `--error-budget-allowed-count`, `--labels`, `--unit-filter` (+4 more: `--help`)
