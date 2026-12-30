# `gcloud dns dns-keys`

Manage Cloud DNS DNSKEY records. Back to [index](index.md).

### `describe`

Show details about a DNS key resource.

```bash
gcloud dns dns-keys describe KEY-ID
gcloud dns dns-keys describe --zone=my_zone 3
gcloud dns dns-keys describe --zone=my_zone 3 --format='value(ds_record())'
```

- `--zone`: The name of the managed-zone the DNSKEY record belongs to

### `list`

List DNS key resources.

```bash
gcloud dns dns-keys list
gcloud dns dns-keys list --zone=my_zone
gcloud dns dns-keys list --zone=my_zone --filter='type=keySigning'               --format='value(ds_record())'
```

- `--zone`: The name of the managed-zone you want to list DNSKEY records for.
- `--filter`: Apply a Boolean filter _EXPRESSION_ to each resource item to be listed. If the…

Flags: `--limit`, `--sort-by`
