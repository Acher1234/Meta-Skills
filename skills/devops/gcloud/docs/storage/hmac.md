# `gcloud storage hmac`

Manage Cloud Storage service account HMAC keys. Back to [index](index.md).

### `create`  ⚠️ write

Add a service account HMAC.

```bash
gcloud storage hmac create SERVICE_ACCOUNT
gcloud storage hmac create test.service.account@test_project.iam.gserviceaccount.com
```

### `delete`  ⚠️ write

Remove a service account HMAC.

```bash
gcloud storage hmac delete ACCESS_ID
gcloud storage hmac delete GOOG56JBMFZX6PMPTQ62VD2
gcloud storage hmac delete
```

### `describe`

Describes a service account HMAC key.

```bash
gcloud storage hmac describe ACCESS_ID
gcloud storage hmac describe GOOG56JBMFZX6PMPTQ62VD2
```

### `list`

List service account HMAC keys.

```bash
gcloud storage hmac list
gcloud storage hmac list --all --long
gcloud storage hmac list --service-account=test.sa@test.iam.gserviceaccount.com
```

- `--all`: Shows all keys, including recently deleted keys.
- `--long`: Use long listing format, showing the full metadata for each key excluding the…
- `--service-account`: Filter keys for the provided service account email.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Change the status of a service account HMAC.

```bash
gcloud storage hmac update ACCESS_ID (--activate \| --deactivate)
gcloud storage hmac update GOOG56JBMFZX6PMPTQ62VD2 --activate
gcloud storage hmac update GOOG56JBMFZX6PMPTQ62VD2 --deactivate --etag=M42da=
```

- `--activate`: Sets the state of the specified key to `ACTIVE`.
- `--deactivate`: Sets the state of the specified key to `INACTIVE`.
- `--etag`: If provided, the update will only be performed if the specified etag matches…
