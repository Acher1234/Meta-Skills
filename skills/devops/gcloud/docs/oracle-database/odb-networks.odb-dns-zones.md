# `gcloud oracle-database odb-networks odb-dns-zones`

Manage Odb Dns Zone resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new OdbDnsZone.

```bash
gcloud oracle-database odb-networks odb-dns-zones create ODB_DNS_ZONE --domain
gcloud oracle-database odb-networks odb-dns-zones create my-odb-dns-zone --odb-network=my-odbnetwork --domain=abc.example.com. --location=us-east4
```

- `--domain`: The DNS suffix for the zone. Ex: abc.example.com.
- `--location`: The location id of the odbDnsZone resource. To set the `location` attribute: *…
- `--odb-network`: The odbNetwork id of the odbDnsZone resource. To set the `odb-network`…

Flags: `--async`, `--labels`, `--request-id`

### `delete`  ⚠️ write

Delete an OdbDnsZone.

```bash
gcloud oracle-database odb-networks odb-dns-zones delete ODB_DNS_ZONE
gcloud oracle-database odb-networks odb-dns-zones delete my-odb-dns-zone --odb-network=my-odbnetwork --location=us-east4
```

- `--location`: The location id of the odbDnsZone resource. To set the `location` attribute: *…
- `--odb-network`: The odbNetwork id of the odbDnsZone resource. To set the `odb-network`…

Flags: `--async`, `--request-id`

### `describe`

Get details of an OdbDnsZone.

```bash
gcloud oracle-database odb-networks odb-dns-zones describe ODB_DNS_ZONE
gcloud oracle-database odb-networks odb-dns-zones describe my-odb-dns-zone --odb-network=my-odbnetwork --location=us-east4
```

- `--location`: The location id of the odbDnsZone resource. To set the `location` attribute: *…
- `--odb-network`: The odbNetwork id of the odbDnsZone resource. To set the `odb-network`…

### `list`

List all OdbDnsZones.

```bash
gcloud oracle-database odb-networks odb-dns-zones list --odb-network
gcloud oracle-database odb-networks odb-dns-zones list --odb-network=my-odbnetwork --location=us-east4
```

- `--odb-network`: ID of the odbNetwork or fully qualified identifier for the odbNetwork. To set…
- `--location`: The location id of the odbNetwork resource. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update labels of an OdbDnsZone.

```bash
gcloud oracle-database odb-networks odb-dns-zones update ODB_DNS_ZONE
gcloud oracle-database odb-networks odb-dns-zones update my-odb-dns-zone --odb-network=my-odbnetwork --location=us-east4 --update-labels=env=prod,team=oasis
gcloud oracle-database odb-networks odb-dns-zones update my-odb-dns-zone --odb-network=my-odbnetwork --location=us-east4 --remove-labels=team
```

- `--location`: The location id of the odbDnsZone resource. To set the `location` attribute: *…
- `--odb-network`: The odbNetwork id of the odbDnsZone resource. To set the `odb-network`…
- `--update-labels`: Update labels value or add key value pair. Labels or tags associated with the…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--async`, `--labels`, `--request-id` (+1 more: `--help`)
