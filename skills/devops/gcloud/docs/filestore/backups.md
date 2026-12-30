# `gcloud filestore backups`

Create and manage Filestore backups. Back to [index](index.md).

### `create`  ⚠️ write

Create a Filestore backup.

```bash
gcloud filestore backups create BACKUP --file-share --instance (--instance-location \| --instance-zone) --region
gcloud filestore backups create my-backup --instance=my-instance --file-share=my-fs --instance-zone=us-central1-c --region=us-central1 --description="My backup description"
```

- `--region`: Region (e.g. us-central1) for the backup.
- `--instance-location`: Region of the Filestore instance.
- `--instance`: Share name of the Filestore instance you want to backup.
- `--file-share`: File share name on the Filestore instance to backup.
- `--instance-zone`: Zone of the Filestore instance.

Flags: `--async`, `--description`, `--kms-key`, `--labels`, `--tags`

### `delete`  ⚠️ write

Delete a Filestore backup.

```bash
gcloud filestore backups delete BACKUP --region
gcloud filestore backups delete my-backup --region=us-central1
```

- `--region`: Compute region (e.g. us-central1) for the backup.

Flags: `--async`

### `describe`

Describe a Filestore backup.

```bash
gcloud filestore backups describe BACKUP --region
gcloud filestore backups describe my-backup --region=us-central1
```

- `--region`: Region (e.g. us-central1) for the backup.

### `list`

List Filestore backups.

```bash
gcloud filestore backups list
gcloud filestore backups list --limit=5
```

- `--region`: The region of the Backups to display. If unspecified, all backups will be…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Filestore backup.

```bash
gcloud filestore backups update BACKUP --region
gcloud filestore backups update my-backup --region=us-central1 --description="A new description."
```

- `--region`: Compute region (e.g. us-central1) for the backup.
- `--description`: Description of the backup.

Flags: `--async` (+3 more: `--help`)
