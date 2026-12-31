# `gcloud firestore change-streams`

Manage Cloud Firestore ChangeStreams. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud Firestore change stream.

```bash
gcloud firestore change-streams create CHANGE_STREAM (--collection-group-scope \| --database-scope)
```

- `--collection-group-scope`: Create a collection-group-scoped change stream for the specified collection…
- `--database-scope`: Create a database-scoped change stream.

Flags: `--database`, `--retention`

### `delete`  ⚠️ write

Delete a Cloud Firestore change stream.

```bash
gcloud firestore change-streams delete CHANGE_STREAM --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

Flags: `--etag`

### `describe`

Describe a Cloud Firestore change stream.

```bash
gcloud firestore change-streams describe CHANGE_STREAM --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

### `list`

List change streams under a Firestore database.

```bash
gcloud firestore change-streams list --database
```

- `--database`: The database to operate on. For example, to operate on database `foo`: $…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
