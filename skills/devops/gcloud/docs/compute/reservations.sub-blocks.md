# `gcloud compute reservations sub-blocks`

Manage Compute Engine reservation sub blocks. Back to [index](index.md).

### `describe`

Describe a Compute Engine reservation sub-block.

```bash
gcloud compute reservations sub-blocks describe RESERVATION --block-name --sub-block-name
gcloud compute reservations sub-blocks describe exr1 --zone=my-zone --block-name=my-block --sub-block-name=my-sub-block
```

- `--block-name`: The name of the reservation block.
- `--sub-block-name`: The name of the reservation sub block.
- `--zone`: Zone of the reservation to describe. If not specified and the `compute/zone`…

Flags: `--full-view`

### `get-version`

Get the version of a reservation sub-block.

```bash
gcloud compute reservations sub-blocks get-version RESERVATION --block-name --sub-block-name
gcloud compute reservations sub-blocks get-version exr-1 --zone=ZONE --block-name=block-1           --sub-block-name=sub-block-1 --current
```

- `--block-name`: The name of the reservation block.
- `--sub-block-name`: The name of the reservation sub block.
- `--zone`: Zone of the reservation to get-version. If not specified and the…
- `--current`: Return the applied component versions (`currentComponentVersions`) for the…

Flags: `--target`

### `list`

List Compute Engine reservation sub-blocks.

```bash
gcloud compute reservations sub-blocks list RESERVATION --block-name
gcloud compute reservations sub-blocks list extended-reservation --block-name=my-block --zone=us-central1-a --project=my-project
gcloud compute reservations sub-blocks list extended-reservation --block-name=my-block --zone=us-central1-a --project=my-project --uri
```

- `--block-name`: The name of the reservation block.
- `--zone`: Zone of the reservation to list. If not specified and the `compute/zone`…
- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `perform-maintenance`  ⚠️ write

Perform maintenance on a reservation sub-block.

```bash
gcloud compute reservations sub-blocks perform-maintenance RESERVATION --block-name --sub-block-name
gcloud compute reservations sub-blocks perform-maintenance exr-1 --zone=ZONE --block-name=block-1 --sub-block-name=sub-block-1
```

- `--block-name`: The name of the reservation block.
- `--sub-block-name`: The name of the reservation sub block.
- `--zone`: Zone of the reservation to perform-maintenance. If not specified and the…

### `report-subblock-as-faulty`  ⚠️ write

Report a sub-block within a reservation as faulty.

```bash
gcloud compute reservations sub-blocks report-subblock-as-faulty RESERVATION --block-name --disruption-schedule --failure-component --fault-reasons --sub-block-name
gcloud compute reservations sub-blocks report-subblock-as-faulty exr-1 --zone=ZONE --block-name=block-1           --sub-block-name=sub-block-1           --disruption-schedule=IMMEDIATE           --fault-reasons=behavior=PERFORMANCE,description="performance issues"           --failure-component=NVLINK_SWITCH
```

- `--block-name`: The name of the reservation block.
- `--sub-block-name`: The name of the reservation sub block.
- `--disruption-schedule`: The disruption schedule for the sub-block. _DISRUPTION_SCHEDULE_ must be (only…
- `--fault-reasons`: The reasons for reporting the sub-block as faulty. You can repeat this flag.…
- `--failure-component`: The component that experienced the fault. _FAILURE_COMPONENT_ must be one of:…

Flags: `--zone`

### `set-iam-policy`  ⚠️ write

Set the IAM policy binding for a Compute Engine reservation sub-block.

```bash
gcloud compute reservations sub-blocks set-iam-policy RESERVATION POLICY_FILE --block-name --sub-block-name
gcloud compute reservations sub-blocks set-iam-policy my-reservation policy.json --zone=us-central1-a --block-name=my-block --sub-block-name=my-sub-block
```

- `--block-name`: The name of the reservation block.
- `--sub-block-name`: The name of the reservation sub block.
- `--zone`: Zone of the reservation to set-iam-policy. If not specified and the…

### `test-iam-permissions`

Test IAM permissions on a Compute Engine reservation sub-block.

```bash
gcloud compute reservations sub-blocks test-iam-permissions RESERVATION --block-name --permissions --sub-block-name
gcloud compute reservations sub-blocks test-iam-permissions my-reservation --zone=us-central1-a --block-name=my-block --sub-block-name=my-sub-block --permissions=compute.reservations.get,compute.reservations.update
```

- `--block-name`: The name of the reservation block.
- `--sub-block-name`: The name of the reservation sub block.
- `--permissions`: Set of permissions to check for the resource.
- `--zone`: Zone of the reservation to test-iam-permissions. If not specified and the…
