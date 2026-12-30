# `gcloud filestore instances`

Create and manage Filestore instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a Filestore instance.

```bash
gcloud filestore instances create INSTANCE --file-share --network
gcloud filestore instances create my-instance --zone=us-central1-c --tier=BASIC_HDD --file-share=name=my_vol,capacity=1TB --network=name=default
gcloud filestore instances create my-ent-instance --zone=us-central1 --tier=ENTERPRISE --file-share=name=my_vol,capacity=2TB --network=name=my-network
```

- `--file-share`: File share configuration for an instance. Specifying both `name` and…
- `--network`: Network configuration for a Cloud Filestore instance. Specifying…
- `--location`: Location of the Cloud Filestore instance/operation.
- `--region`: Region of the Cloud Filestore instance.
- `--zone`: The zone of the instance. To set the `zone` attribute: * provide the argument…

Flags: `--async`, `--deletion-protection`, `--deletion-protection-reason`, `--description`, `--kms-key`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--labels`, `--performance`, `--protocol`, `--source-instance`, `--tags`, `--tier`

### `delete`  ⚠️ write

Delete a Filestore instance.

```bash
gcloud filestore instances delete INSTANCE
gcloud filestore instances delete NAME --zone=us-central1-c
```

- `--location`: Location of the Cloud Filestore instance/operation.
- `--region`: Region of the Cloud Filestore instance.
- `--zone`: The zone of the instance. To set the `zone` attribute: * provide the argument…

Flags: `--async`, `--force`

### `describe`

Show metadata for a Filestore instance.

```bash
gcloud filestore instances describe INSTANCE
gcloud filestore instances describe NAME --location=us-central1-c
```

- `--region`: Region of the Cloud Filestore instance.
- `--zone`: The zone of the instance. To set the `zone` attribute: * provide the argument…
- `--location`: Location of the Cloud Filestore instance/operation.

### `list`

List Filestore instances.

```bash
gcloud filestore instances list
gcloud filestore instances list --limit=5 --sort-by=~name
```

- `--location`: Location of the Cloud Filestore instance/operation.
- `--region`: Region of the Cloud Filestore instance.
- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…
- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--filter`, `--page-size`, `--uri`

### `pause-replica`  ⚠️ write

Pause a Filestore replica instance.

```bash
gcloud filestore instances pause-replica INSTANCE
gcloud filestore instances pause-replica my-replica-instance --zone=us-central1
```

- `--location`: Location of the Filestore instance to pause.
- `--zone`: The zone of the Filestore instance. To set the `zone` attribute: * provide the…

Flags: `--async`

### `promote-replica`  ⚠️ write

Promote a Filestore standby replication instance.

```bash
gcloud filestore instances promote-replica INSTANCE
gcloud filestore instances promote-replica my-replica-instance --zone=us-central1
gcloud filestore instances promote-replica my-active-instance --zone=us-west1 \
```

- `--location`: Location of the Filestore instance to promote.
- `--zone`: The zone of the Filestore instance. To set the `zone` attribute: * provide the…

Flags: `--async`, `--peer-instance`

### `restore`  ⚠️ write

Restore a Filestore instance from a backup.

```bash
gcloud filestore instances restore INSTANCE --file-share --source-backup --source-backup-region
gcloud filestore instances restore my-instance --zone=europe-west3-a --file-share=vol1 --source-backup=my-backup --source-backup-region=europe-west3
```

- `--file-share`: File share to restore from the backup.
- `--source-backup`: Name of the Filestore backup to restore from.
- `--source-backup-region`: Region of the Filestore backup to restore from.
- `--zone`: The zone of the Filestore instance. To set the `zone` attribute: * provide the…

Flags: `--async`

### `resume-replica`  ⚠️ write

Resume a Filestore replica instance.

```bash
gcloud filestore instances resume-replica INSTANCE
gcloud filestore instances resume-replica my-replica-instance --zone=us-central1-c
```

- `--location`: Location of the Filestore instance to resume.
- `--zone`: The zone of the Filestore instance. To set the `zone` attribute: * provide the…

Flags: `--async`

### `revert`  ⚠️ write

Revert a Filestore instance.

```bash
gcloud filestore instances revert INSTANCE --target-snapshot
gcloud filestore instances revert my-instance --target-snapshot=my-snapshot --location=us-central1
```

- `--target-snapshot`: Name of the Filestore snapshot to revert to.
- `--location`: The location of the Filestore instance. To set the `location` attribute: *…

Flags: `--async`

### `update`  ⚠️ write

Update a Filestore instance.

```bash
gcloud filestore instances update INSTANCE
gcloud filestore instances update NAME --description="A new description."
gcloud filestore instances update NAME --update-labels=key1=value1 --remove-labels=key2
```

- `--location`: Location of the Cloud Filestore instance/operation.
- `--region`: Region of the Cloud Filestore instance.
- `--zone`: The zone of the instance. To set the `zone` attribute: * provide the argument…
- `--description`: A description of the Cloud Filestore instance.
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--async`, `--deletion-protection`, `--deletion-protection-reason`, `--file-share`, `--performance` (+3 more: `--help`)
