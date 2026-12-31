# `gcloud firestore backups schedules`

Manage the backup schedules for a Cloud Firestore Database. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Cloud Firestore backup schedule.

```bash
gcloud firestore backups schedules create --database --recurrence --retention
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…
- `--recurrence`: The recurrence settings of a backup schedule. Currently only daily and weekly…
- `--retention`: The rention of the backup. At what relative time in the future, compared to…

Flags: `--day-of-week`

### `delete`  ⚠️ write

Deletes a Cloud Firestore backup schedule.

```bash
gcloud firestore backups schedules delete --backup-schedule --database
```

- `--backup-schedule`: The backup schedule to operate on. For example, to operate on backup schedule…
- `--database`: The database to operate on. For example, to operate on database `foo`: $…

### `describe`

Describes a Cloud Firestore backup schedule.

```bash
gcloud firestore backups schedules describe --backup-schedule --database
```

- `--backup-schedule`: The backup schedule to operate on. For example, to operate on backup schedule…
- `--database`: The database to operate on. For example, to operate on database `foo`: $…

### `list`

Lists backup schedules under a Cloud Firestore database.

```bash
gcloud firestore backups schedules list --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Updates a Cloud Firestore backup schedule.

```bash
gcloud firestore backups schedules update --backup-schedule --database
```

- `--backup-schedule`: The backup schedule to operate on. For example, to operate on backup schedule…
- `--database`: The database to operate on. For example, to operate on database `foo`: $…

Flags: `--retention`
