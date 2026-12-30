# `gcloud dns record-sets changes`

View details about changes to your Cloud DNS record-sets. Back to [index](index.md).

### `describe`

View the details of a change.

```bash
gcloud dns record-sets changes describe CHANGE_ID --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.

### `list`

View the list of changes that have been made to your record-sets.

```bash
gcloud dns record-sets changes list --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--sort-order`, `--uri`
