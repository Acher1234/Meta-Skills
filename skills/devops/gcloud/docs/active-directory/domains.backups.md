# `gcloud active-directory domains backups`

Managed Microsoft AD Backups. Back to [index](index.md).

### `create`  ⚠️ write

Create a Managed Microsoft AD domain backup.

```bash
gcloud active-directory domains backups create BACKUP
gcloud active-directory domains backups create my-backup --domain=my-domain.com --project=my-proj --async
```

- `--domain`: The fully-qualified domain name of the Microsoft Active Directory domain. To…
- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--labels`

### `delete`  ⚠️ write

Delete a Managed Microsoft AD domain backup.

```bash
gcloud active-directory domains backups delete BACKUP
gcloud active-directory domains backups delete projects/my-proj/locations/global/domains/my-domain.com/backups/my-backup --async
```

- `--async`: Return immediately, without waiting for the operation in progress to complete.

Flags: `--domain`

### `describe`

Describe a Managed Microsoft AD domain backup.

```bash
gcloud active-directory domains backups describe BACKUP
gcloud active-directory domains backups describe projects/my-proj/locations/global/domains/my-domain.com/backups/my-backup
```

Flags: `--domain`

### `list`

List all Managed Microsoft AD domain backups.

```bash
gcloud active-directory domains backups list --domain
gcloud active-directory domains backups list --project=my-project --domain=my-domain.com --limit=5
```

- `--domain`: ID of the domain or fully qualified identifier for the domain. To set the…
- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Managed Microsoft AD domain backup.

```bash
gcloud active-directory domains backups update BACKUP
gcloud active-directory domains backups update projects/my-proj/locations/global/domains/my-domain.com/backups/my-backup --update-labels=l1=1,l2=2
```

- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags: `--async`, `--domain` (+2 more: `--help`)
