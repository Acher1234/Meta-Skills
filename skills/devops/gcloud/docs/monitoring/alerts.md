# `gcloud monitoring alerts`

Manage Cloud Monitoring alerts. Back to [index](index.md).

### `describe`

Describe an alert.

```bash
gcloud monitoring alerts describe ALERT
gcloud monitoring alerts describe MY-ALERT
gcloud monitoring alerts describe MY-ALERT --format=json
```

### `list`

List alerts.

```bash
gcloud monitoring alerts list
gcloud monitoring alerts list --filter="state=OPEN"
gcloud monitoring alerts list --sort-by=open_time
```

- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…
- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--limit`, `--page-size`, `--uri`
