# `gcloud looker backups`

Manage Looker instances. Back to [index](index.md).

### `create`  ⚠️ write

Create a backup of a Looker instance.

```bash
gcloud looker backups create --instance --region
gcloud looker backups create --instance='my-looker-instance' --region='us-central1'
```

- `--region`: The name of the Looker region of the instance. Overrides the default…
- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…

Flags: `--endpoint-mode`

### `delete`  ⚠️ write

Delete a backup of a Looker instance.

```bash
gcloud looker backups delete BACKUP
gcloud looker backups delete c24ad631-ad83-42f0-9f98-41e2b493263e --instance='my-looker-instance'
```

- `--region`: The name of the Looker region of the backup. Overrides the default…
- `--instance`: The name of the Looker instance. To set the `instance` attribute: * provide…

Flags: `--async`, `--endpoint-mode`

### `describe`

Show metadata of a backup for a Looker instance.

```bash
gcloud looker backups describe BACKUP
gcloud looker backups describe c24ad631-ad83-42f0-9f98-41e2b493263e  --instance='my-looker-instance' --region='us-central1'
```

- `--region`: The name of the Looker region of the backup. Overrides the default…
- `--instance`: The name of the Looker instance. To set the `instance` attribute: * provide…

Flags: `--endpoint-mode`

### `list`

List backups of a Looker instance.

```bash
gcloud looker backups list --instance
gcloud looker backups list --instance='my-looker-instance' --limit=5 --region='us-central1'
```

- `--instance`: ID of the instance or fully qualified identifier for the instance. To set the…
- `--region`: The name of the Looker region of the instance. Overrides the default…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--endpoint-mode`, `--filter`, `--page-size`, `--sort-by`, `--uri`
