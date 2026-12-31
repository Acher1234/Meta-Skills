# `gcloud bms instances`

Manage bare metal instances in Bare Metal Solution. Back to [index](index.md).

### `describe`

Describe a Bare Metal solution instance.

```bash
gcloud bms instances describe INSTANCE
gcloud bms instances describe my-instance --project=my-project --region=us-central1
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

### `disable-serial-console`  ⚠️ write

Disable interactive serial console for a Bare Metal Solution instance.

```bash
gcloud bms instances disable-serial-console INSTANCE
gcloud bms instances disable-serial-console test-instance
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `enable-serial-console`  ⚠️ write

Enable interactive serial console for a Bare Metal Solution instance.

```bash
gcloud bms instances enable-serial-console INSTANCE
gcloud bms instances enable-serial-console test-instance
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `list`

List Bare Metal Solution instances in a project.

```bash
gcloud bms instances list
gcloud bms instances list --region=us-central1
gcloud bms instances list
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`

### `rename`  ⚠️ write

Rename a Bare Metal Solution instance.

```bash
gcloud bms instances rename INSTANCE --new-name
gcloud bms instances rename my-instance --new-name=my-new-instance-name --region=us-central1 --project=bms-example-project
```

- `--new-name`: New instance name for renaming an already existing instance.
- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

### `reset`  ⚠️ write

Reset a Bare Metal Solution instance.

```bash
gcloud bms instances reset INSTANCE
gcloud bms instances reset test-instance
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `start`  ⚠️ write

Start a Bare Metal Solution instance.

```bash
gcloud bms instances start INSTANCE
gcloud bms instances start test-instance
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `stop`  ⚠️ write

Stop a Bare Metal Solution instance.

```bash
gcloud bms instances stop INSTANCE
gcloud bms instances stop test-instance
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `update`  ⚠️ write

Update a Bare Metal Solution instance.

```bash
gcloud bms instances update INSTANCE
gcloud bms instances update my-instance  --region=us-central1 --update-labels=key1=value1
gcloud bms instances update my-instance --region=us-central1 --clear-labels
```

- `--region`: Region of the resource. To set the `region` attribute: * provide the argument…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…
- `--clear-labels`: Remove all labels. If `--update-labels` is also specified then…

Flags: `--async`, `--enable-hyperthreading`, `--os-image` (+1 more: `--help`)
