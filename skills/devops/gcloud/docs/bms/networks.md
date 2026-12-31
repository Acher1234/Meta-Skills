# `gcloud bms networks`

Manage networks in Bare Metal Solution. Back to [index](index.md).

### `describe`

Describe a Bare Metal solution network.

```bash
gcloud bms networks describe NETWORK
gcloud bms networks describe my-network --project=my-project --region=us-central1
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

### `list`

List Bare Metal Solution networks in a project.

```bash
gcloud bms networks list
gcloud bms networks list --region=us-central1
gcloud bms networks list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`

### `list-ip-reservations`

List IP range reservations for Bare Metal Solution networks in a project.

```bash
gcloud bms networks list-ip-reservations
gcloud bms networks list-ip-reservations --region=us-central1
gcloud bms networks list-ip-reservations
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`

### `rename`  ⚠️ write

Rename a Bare Metal Solution network.

```bash
gcloud bms networks rename NETWORK --new-name
gcloud bms networks rename my-network --new-name=my-new-network-name --region=us-central1 --project=bms-example-project
```

- `--new-name`: New network name for renaming an already existing network.
- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

### `update`  ⚠️ write

Update a Bare Metal Solution network.

```bash
gcloud bms networks update NETWORK
gcloud bms networks update my-network  --region=us-central1 --update-labels=key1=value1
gcloud bms networks update my-network --region=us-central1 --clear-labels
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--clear-labels`: Remove all labels. If `--update-labels` is also specified then…

Flags: `--async` (+4 more: `--help`)
