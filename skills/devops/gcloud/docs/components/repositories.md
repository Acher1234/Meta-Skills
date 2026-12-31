# `gcloud components repositories`

Manage additional component repositories for Trusted Tester programs. Back to [index](index.md).

### `add`  ⚠️ write

Add a new Trusted Tester component repository.

```bash
gcloud components repositories add URL …
gcloud components repositories add http://repo.location.com
```

### `list`

List any Trusted Tester component repositories you have registered.

```bash
gcloud components repositories list
gcloud components repositories list
```

Flags: `--filter`, `--limit`, `--sort-by`

### `remove`  ⚠️ write

Remove a registered Trusted Test component repository.

```bash
gcloud components repositories remove [URL …]
gcloud components repositories remove
```

Flags: `--all`
