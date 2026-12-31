# `gcloud firestore user-creds`

Manage the user creds for a Cloud Firestore Database. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Cloud Firestore user creds.

```bash
gcloud firestore user-creds create USER_CREDS --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

### `delete`  ⚠️ write

Deletes a Cloud Firestore user creds.

```bash
gcloud firestore user-creds delete USER_CREDS --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

### `describe`

Describes a Cloud Firestore user creds.

```bash
gcloud firestore user-creds describe USER_CREDS --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

### `disable`  ⚠️ write

Disables a Cloud Firestore user creds.

```bash
gcloud firestore user-creds disable USER_CREDS --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

### `enable`  ⚠️ write

Enables a Cloud Firestore user creds.

```bash
gcloud firestore user-creds enable USER_CREDS --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

### `list`

Lists user creds under a Cloud Firestore database.

```bash
gcloud firestore user-creds list --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `reset-password`  ⚠️ write

Resets a Cloud Firestore user creds.

```bash
gcloud firestore user-creds reset-password USER_CREDS --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…
