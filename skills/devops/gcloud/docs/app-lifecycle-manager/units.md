# `gcloud app-lifecycle-manager units`

Manage App Lifecycle Manager units. Back to [index](index.md).

### `create`  ⚠️ write

Create a unit.

```bash
gcloud app-lifecycle-manager units create UNIT
gcloud app-lifecycle-manager units create my-unit --location=us-central1 --unit-kind=my-unit-kind
gcloud app-lifecycle-manager units create my-unit --location=us-central1 --unit-kind=my-unit-kind --tenant=my-tenant --management-mode=user --labels=env=prod
```

- `--location`: For resources [unit, tenant, unit-kind], provides fallback value for resource…
- `--unit-kind`: ID of the unitKind or fully qualified identifier for the unitKind. To set the…
- `--tenant`: ID of the tenant or fully qualified identifier for the tenant. To set the…
- `--management-mode`: Management mode of the unit, which indicates whether the lifecycle of the unit…
- `--labels`: Labels on the resource, which can be used for categorization, similar to…

Flags: `--application`, `--maintenance-pinned-until-time`

### `delete`  ⚠️ write

Delete a unit.

```bash
gcloud app-lifecycle-manager units delete UNIT
gcloud app-lifecycle-manager units delete my-unit --location=us-central1
gcloud app-lifecycle-manager units delete my-unit --location=us-central1 --quiet
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `unit` on…

### `describe`

Describe a unit.

```bash
gcloud app-lifecycle-manager units describe UNIT
gcloud app-lifecycle-manager units describe my-unit --location=us-central1
gcloud app-lifecycle-manager units describe my-unit --location=us-central1 --format="yaml(state,release)"
```

- `--location`: Location ID To set the `location` attribute: * provide the argument `unit` on…

### `list`

List units.

```bash
gcloud app-lifecycle-manager units list
gcloud app-lifecycle-manager units list --location=us-central1
gcloud app-lifecycle-manager units list --filter="labels.env=prod" --format="value(name)"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a unit.

```bash
gcloud app-lifecycle-manager units update UNIT
gcloud app-lifecycle-manager units update my-unit --location=us-central1 --update-labels=env=prod
gcloud app-lifecycle-manager units update my-unit --location=us-central1 --maintenance-pinned-until-time=2099-12-31T23:59:59Z
```

- `--location`: For resources [unit, tenant, unit-kind], provides fallback value for resource…
- `--update-labels`: Update labels value or add key value pair. Labels on the resource, which can…
- `--maintenance-pinned-until-time`: Time until which the release of the unit is pinned. Until this time, changes…

Flags: `--application`, `--labels`, `--tenant`, `--unit-kind` (+5 more: `--help`)
