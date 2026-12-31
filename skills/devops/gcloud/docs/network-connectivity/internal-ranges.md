# `gcloud network-connectivity internal-ranges`

Manage internal ranges. Back to [index](index.md).

### `create`  ⚠️ write

Create a new internal range.

```bash
gcloud network-connectivity internal-ranges create INTERNAL_RANGE (--ip-cidr-range) --network
gcloud network-connectivity internal-ranges create my-range --ip-cidr-range="192.168.0.0/25" --network="https://www.googleapis.com/compute/v1/projects/my-project/locations/global/networks/my-network" --project=my-project
gcloud network-connectivity internal-ranges create my-range --prefix-length=25 --network="my-network" --project=my-project
```

- `--ip-cidr-range`: IP range that this internal range defines.
- `--network`: The URL or resource ID of the network in which to reserve the internal range.…
- `--region`: The location ID. To set the `region` attribute: * provide the argument…
- `--prefix-length`: An alternative to ip-cidr-range. Can be set when trying to create a…

Flags: `--allocation-strategy`, `--async`, `--description`, `--exclude-cidr-ranges`, `--first-available-ranges-lookup-size`, `--immutable`, `--labels`, `--migration-source`, `--migration-target`, `--overlaps`, `--peering`, `--purpose`, `--target-cidr-range`, `--usage`

### `delete`  ⚠️ write

Delete an internal range.

```bash
gcloud network-connectivity internal-ranges delete INTERNAL_RANGE
gcloud network-connectivity internal-ranges delete my-range
```

- `--region`: The location ID. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe an internal range.

```bash
gcloud network-connectivity internal-ranges describe INTERNAL_RANGE
gcloud network-connectivity internal-ranges describe my-range
```

- `--region`: The location ID. To set the `region` attribute: * provide the argument…

### `list`

List internal ranges.

```bash
gcloud network-connectivity internal-ranges list
gcloud network-connectivity internal-ranges list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update an internal range.

```bash
gcloud network-connectivity internal-ranges update INTERNAL_RANGE
gcloud network-connectivity internal-ranges update my-range --ip-cidr-range="192.168.0.0/24"
gcloud network-connectivity internal-ranges update my-range --prefix-length=24
```

- `--region`: The location ID. To set the `region` attribute: * provide the argument…
- `--ip-cidr-range`: IP range that this internal range defines.
- `--prefix-length`: An alternative to ip-cidr-range. Can be set when trying to create a…

Flags: `--async`, `--description`, `--labels`, `--overlaps` (+2 more: `--help`)
