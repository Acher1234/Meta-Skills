# `gcloud app logs`

Manage your App Engine logs. Back to [index](index.md).

### `read`

Reads log entries for the current App Engine app.

```bash
gcloud app logs read
gcloud app logs read
gcloud app logs read --level=warning
```

- `--level`: Filter entries with severity equal to or higher than a given level. _LEVEL_…

Flags: `--limit`, `--logs`, `--service`, `--version`

### `tail`

Streams logs for App Engine apps.

```bash
gcloud app logs tail
gcloud app logs tail
gcloud app logs tail --service=s1 --version=v1 --level=warning
```

- `--service`: Limit to specific service.
- `--version`: Limit to specific version.
- `--level`: Filter entries with severity equal to or higher than a given level. _LEVEL_…

Flags: `--logs`
