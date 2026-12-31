# `gcloud firestore indexes composite`

Manage composite indexes for Cloud Firestore. Back to [index](index.md).

### `create`  ⚠️ write

Create a new composite index.

```bash
gcloud firestore indexes composite create --collection-group --field-config
gcloud firestore indexes composite create --collection-group=Events --field-config=field-path=user-id,order=descending --field-config=field-path=timestamp,order=descending
gcloud firestore indexes composite create --database=(default) --collection-group=Events --field-config=field-path=user-id,order=descending --field-config=field-path=timestamp,order=descending
```

- `--collection-group`: ID of the collection group or fully qualified identifier for the collection…
- `--field-config`: Required, Configuration for an index field. *array-config*::: Specifies the…
- `--database`: Database of the collection group. To set the `database` attribute: * provide…

Flags: `--api-scope`, `--async`, `--density`, `--multikey`, `--query-scope`, `--search-index-options`, `--unique`

### `delete`  ⚠️ write

Delete the given composite index.

```bash
gcloud firestore indexes composite delete INDEX
gcloud firestore indexes composite delete 3421ef
gcloud firestore indexes composite delete 3421ef --database=(default)
```

- `--database`: Database of the composite index. To set the `database` attribute: * provide…

### `describe`

Describe the given composite index.

```bash
gcloud firestore indexes composite describe INDEX
gcloud firestore indexes composite describe 3421ef
gcloud firestore indexes composite describe 3421ef --database=(default)
```

- `--database`: Database of the composite index. To set the `database` attribute: * provide…

### `list`

List composite indexes.

```bash
gcloud firestore indexes composite list
gcloud firestore indexes composite list
gcloud firestore indexes composite list --database=(default)
```

- `--database`: Database of the collection group. To set the `database` attribute: * provide…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
