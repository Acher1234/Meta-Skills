# `gcloud run revisions`

View and manage your Cloud Run revisions. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a revision.

```bash
gcloud run revisions delete REVISION
gcloud run revisions delete <revision-name>
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--async`, `--endpoint-mode`, `--namespace`

### `describe`

Obtain details about revisions.

```bash
gcloud run revisions describe REVISION
gcloud run revisions describe --region=us-central1 my-service-00001-abc
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…

Flags: `--endpoint-mode`, `--namespace`

### `list`

List available revisions.

```bash
gcloud run revisions list
gcloud run revisions list --service=foo
```

- `--region`: Region in which the resource can be found. Alternatively, set the property…
- `--service`: Limit matched revisions to the given service.

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
