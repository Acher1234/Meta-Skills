# `gcloud storage folders`

Manage Cloud Storage folders. Back to [index](index.md).

### `create`  ⚠️ write

Create folders for hierarchical namespace bucket.

```bash
gcloud storage folders create URL …
gcloud storage folders create gs://my-bucket/folder/
gcloud storage folders create --recursive gs://my-bucket/folder/A/B/C/D
```

- `--recursive`: Recursively create all folders in a given path if they do not alraedy exist.

Flags: `--additional-headers`

### `delete`  ⚠️ write

Delete folders.

```bash
gcloud storage folders delete URLS …
gcloud storage folders delete gs://my-bucket/folder/
```

Flags: `--additional-headers`

### `describe`

Describe hierarchical namesapace bucket folders.

```bash
gcloud storage folders describe URL
gcloud storage folders describe gs://my-bucket/folder/
```

Flags: `--additional-headers`, `--raw`

### `list`

List folders.

```bash
gcloud storage folders list URL …
gcloud storage folders list gs://my-bucket/
gcloud storage folders list gs://my-bucket/parent-folder/
```

Flags: `--additional-headers`, `--filter`, `--limit`, `--page-size`, `--raw`, `--sort-by`, `--uri`
