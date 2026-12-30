# `gcloud dns record-sets`

Manage the record-sets within your managed-zones. Back to [index](index.md).

### `create`  ⚠️ write

Creates a record-set in a managed-zone.

```bash
gcloud dns record-sets create DNS_NAME (--rrdatas) --type --zone
gcloud dns record-sets create foo.bar.com. --rrdatas=1.2.3.4,9.8.7.6 --type=A --ttl=60
gcloud dns record-sets create foo.bar.com. --routing_policy_data="us-centra1=1.2.3.4,2.3.4.5;us-west1=3.4.5.6,9.8.7.6"
```

- `--zone`: Name of the managed zone whose record sets you want to manage.
- `--rrdatas`: DNS data (Address/CNAME/MX info, etc.) of the record-set. This is RDATA; the…
- `--type`: DNS record type of the record-set (e.g. A, AAAA, MX etc.).
- `--location`: Specifies the desired service location the request is sent to. Defaults to…
- `--ttl`: TTL (time to live) for the record-set.

Flags: `--backup-data-trickle-ratio`, `--enable-geo-fencing`, `--enable-health-checking`, `--health-check`, `--routing-policy-backup-data`, `--routing-policy-backup-data-type`, `--routing-policy-backup-item`, `--routing-policy-data`, `--routing-policy-item`, `--routing-policy-primary-data`, `--routing-policy-type`

### `delete`  ⚠️ write

Delete a record-set in a managed-zone.

```bash
gcloud dns record-sets delete DNS_NAME --type --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.
- `--type`: DNS record type of the record-set (e.g. A, AAAA, MX etc.).
- `--location`: Specifies the desired service location the request is sent to. Defaults to…

### `describe`

Describe a record-set in a managed-zone.

```bash
gcloud dns record-sets describe DNS_NAME --type --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.
- `--type`: DNS record type of the record-set (e.g. A, AAAA, MX etc.).
- `--location`: Specifies the desired service location the request is sent to. Defaults to…

### `export`

Export your record-sets into a file.

```bash
gcloud dns record-sets export RECORDS_FILE --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.
- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--zone-file-format`

### `import`  ⚠️ write

Import record-sets into your managed-zone.

```bash
gcloud dns record-sets import RECORDS_FILE --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.
- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--delete-all-existing`, `--replace-origin-ns`, `--skip-soa-update`, `--zone-file-format`

### `list`

View the list of record-sets in a managed-zone.

```bash
gcloud dns record-sets list --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.
- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--filter`, `--limit`, `--name`, `--page-size`, `--sort-by`, `--type`, `--uri`

### `update`  ⚠️ write

Updates a record-set in a managed-zone.

```bash
gcloud dns record-sets update DNS_NAME (--rrdatas) --type --zone
```

- `--zone`: Name of the managed zone whose record sets you want to manage.
- `--rrdatas`: DNS data (Address/CNAME/MX info, etc.) of the record-set. This is RDATA; the…
- `--type`: DNS record type of the record-set (e.g. A, AAAA, MX etc.).
- `--location`: Specifies the desired service location the request is sent to. Defaults to…

Flags: `--backup-data-trickle-ratio`, `--enable-geo-fencing`, `--enable-health-checking`, `--health-check`, `--routing-policy-backup-data`, `--routing-policy-backup-data-type`, `--routing-policy-backup-item`, `--routing-policy-data`, `--routing-policy-item`, `--routing-policy-primary-data`, `--routing-policy-type`, `--ttl`
