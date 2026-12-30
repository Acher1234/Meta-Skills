# `gcloud logging logs`

Manages your project's logs. Back to [index](index.md).

### `delete`  ⚠️ write

Delete all entries from a log in the global ```_Default``` log bucket.

```bash
gcloud logging logs delete LOG_NAME
```

### `list`

List your project's logs.

```bash
gcloud logging logs list
```

- `--location`: Location of the log bucket.

Flags: `--bucket`, `--filter`, `--limit`, `--sort-by`, `--view`
