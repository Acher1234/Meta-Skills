# `gcloud app-lifecycle-manager unit-operations`

Manage App Lifecycle Manager unit operations. Back to [index](index.md).

### `create`  ⚠️ write

Create a unit operation.

```bash
gcloud app-lifecycle-manager unit-operations create UNIT_OPERATION --unit
gcloud app-lifecycle-manager unit-operations create my-unit-operation --location=us-central1 --unit=my-unit --provision --provision-release=my-release
gcloud app-lifecycle-manager unit-operations create my-unit-operation --location=us-central1 --unit=my-unit --deprovision
```

- `--unit`: ID of the unit or fully qualified identifier for the unit. To set the `unit`…
- `--location`: For resources [parent-unit-operation, provision-release, rollout, unit,…
- `--provision`: Provision the unit.
- `--provision-release`: ID of the release or fully qualified identifier for the release. To set the…
- `--deprovision`: Deprovision the unit.

Flags: `--cancel`, `--labels`, `--parent-unit-operation`, `--provision-input-variables`, `--rollout`, `--schedule-start-time`, `--upgrade`, `--upgrade-input-variables`, `--upgrade-release`

### `delete`  ⚠️ write

Delete a unit operation.

```bash
gcloud app-lifecycle-manager unit-operations delete UNIT_OPERATION
gcloud app-lifecycle-manager unit-operations delete my-unit-operation --location=us-central1
gcloud app-lifecycle-manager unit-operations delete my-unit-operation --location=us-central1 --quiet
```

- `--location`: Location ID To set the `location` attribute: * provide the argument…

### `describe`

Describe a unit operation.

```bash
gcloud app-lifecycle-manager unit-operations describe UNIT_OPERATION
gcloud app-lifecycle-manager unit-operations describe my-unit-operation --location=us-central1
gcloud app-lifecycle-manager unit-operations describe my-unit-operation --location=us-central1 --format="yaml(unit,state)"
```

- `--location`: Location ID To set the `location` attribute: * provide the argument…

### `list`

List unit operations.

```bash
gcloud app-lifecycle-manager unit-operations list
gcloud app-lifecycle-manager unit-operations list --location=us-central1
gcloud app-lifecycle-manager unit-operations list --filter="labels.env=prod" --format="value(name)"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a unit operation.

```bash
gcloud app-lifecycle-manager unit-operations update UNIT_OPERATION
gcloud app-lifecycle-manager unit-operations update my-unit-operation --location=us-central1 --cancel
gcloud app-lifecycle-manager unit-operations update my-unit-operation --location=us-central1 --schedule-start-time=2099-01-02T10:00:00Z --update-labels=env=prod
```

- `--location`: For resources [parent-unit-operation, provision-release, rollout,…
- `--cancel`: Attempt to cancel the operation. Cancellation might fail if the operation is…
- `--schedule-start-time`: Start time of the operation. If not set, the start of the next maintenance…
- `--update-labels`: Update labels value or add key value pair. Labels on the resource, which can…

Flags: `--deprovision`, `--labels`, `--parent-unit-operation`, `--provision`, `--provision-input-variables`, `--provision-release`, `--rollout`, `--upgrade`, `--upgrade-input-variables`, `--upgrade-release` (+12 more: `--help`)
