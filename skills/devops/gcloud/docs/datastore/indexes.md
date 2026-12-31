# `gcloud datastore indexes`

Manage your Cloud Datastore indexes. Back to [index](index.md).

### `cleanup`  ⚠️ write

Remove unused datastore indexes based on your local index configuration.

```bash
gcloud datastore indexes cleanup INDEX_FILE
gcloud datastore indexes cleanup ~/myapp/index.yaml
```

Flags: `--database`

### `create`  ⚠️ write

Create new datastore indexes based on your local index configuration.

```bash
gcloud datastore indexes create INDEX_FILE
gcloud datastore indexes create ~/myapp/index.yaml
```

Flags: `--database`

### `describe`

Show details about an Cloud Datastore index.

```bash
gcloud datastore indexes describe INDEX
gcloud datastore indexes describe exampleIndexId
```

### `list`

List Cloud Datastore indexes.

```bash
gcloud datastore indexes list
gcloud datastore indexes list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
