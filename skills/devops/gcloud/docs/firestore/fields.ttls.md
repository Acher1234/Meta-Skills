# `gcloud firestore fields ttls`

Manage Time-to-live metadata for Cloud Firestore. Back to [index](index.md).

### `list`

List all fields used as a Time To Live expiration setting.

```bash
gcloud firestore fields ttls list
gcloud firestore fields ttls list
```

Flags: `--collection-group`, `--database`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update the TTL configuration of the given field.

```bash
gcloud firestore fields ttls update FIELD (--disable-ttl)
gcloud firestore fields ttls update expiry --collection-group=Events --enable-ttl
gcloud firestore fields ttls update expiry --collection-group=Events --disable-ttl
```

- `--disable-ttl`: Set to make this field no longer the TTL for its collection group.
- `--collection-group`: Collection group of the field. To set the `collection-group` attribute: *…
- `--enable-ttl`: Set to enable this field as the TTL for its collection group.

Flags: `--async`, `--database`, `--expiration-offset`
