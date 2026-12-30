# `gcloud oracle-database database-character-sets`

Manage Database Character Set resources. Back to [index](index.md).

### `list`

List all DatabaseCharacterSets.

```bash
gcloud oracle-database database-character-sets list --location
gcloud oracle-database database-character-sets list --location=us-east4 --filter="character_set_type=character-set"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--page-size`, `--sort-by`, `--uri`
