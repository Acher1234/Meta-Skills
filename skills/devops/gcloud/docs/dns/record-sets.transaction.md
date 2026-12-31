# `gcloud dns record-sets transaction`

Make scriptable and transactional changes to your record-sets. Back to [index](index.md).

### `abort`  ⚠️ write

Abort transaction.

```bash
gcloud dns record-sets transaction abort --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.

Flags: `--transaction-file`

### `add`  ⚠️ write

Append a record-set addition to the transaction.

```bash
gcloud dns record-sets transaction add RRDATAS … --name --ttl --type --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.
- `--name`: DNS or domain name of the record-set to add.
- `--ttl`: TTL (time to live) for the record-set to add.
- `--type`: DNS record type of the record-set to add.

Flags: `--transaction-file`

### `describe`

Describe the transaction.

```bash
gcloud dns record-sets transaction describe --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.

Flags: `--transaction-file`

### `execute`

Execute the transaction on Cloud DNS.

```bash
gcloud dns record-sets transaction execute --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--transaction-file`, `--uri`

### `remove`  ⚠️ write

Append a record-set deletion to the transaction.

```bash
gcloud dns record-sets transaction remove RRDATAS … --name --ttl --type --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.
- `--name`: DNS name of the record-set to be removed.
- `--ttl`: TTL for the record-set to be removed.
- `--type`: Type of the record-set to be removed.

Flags: `--transaction-file`

### `start`  ⚠️ write

Start a transaction.

```bash
gcloud dns record-sets transaction start --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.

Flags: `--skip-soa-update`, `--transaction-file`
