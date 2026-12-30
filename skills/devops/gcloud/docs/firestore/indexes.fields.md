# `gcloud firestore indexes fields`

Manage single-field indexes for Cloud Firestore. Back to [index](index.md).

### `describe`

Describe the index configuration of the given field.

```bash
gcloud firestore indexes fields describe [FIELD]
gcloud firestore indexes fields describe
gcloud firestore indexes fields describe --database=(default)
```

- `--database`: Database of the field. To set the `database` attribute: * provide the argument…

Flags: `--collection-group`

### `list`

List fields with non-default index settings.

```bash
gcloud firestore indexes fields list
gcloud firestore indexes fields list
gcloud firestore indexes fields list --database=(default)
```

- `--database`: Database of the collection group. To set the `database` attribute: * provide…

Flags: `--collection-group`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the index configuration of the given field.

```bash
gcloud firestore indexes fields update FIELD (--clear-exemption \| --disable-indexes \| --index)
gcloud firestore indexes fields update timestamp --collection-group=Events --disable-indexes
gcloud firestore indexes fields update timestamp --database=(default) --collection-group=Events --disable-indexes
```

- `--clear-exemption`: If provided, the field's current index configuration will be reverted to…
- `--index`: An index for the field. This flag can be repeated to provide multiple indexes.…
- `--disable-indexes`: If provided, the field will no longer be indexed at all.
- `--collection-group`: Collection group of the field. To set the `collection-group` attribute: *…
- `--database`: Database of the field. To set the `database` attribute: * provide the argument…

Flags: `--async`
