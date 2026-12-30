# `gcloud database-migration private-connections`

Manage Database Migration Service private connections. Back to [index](index.md).

### `create`  ⚠️ write

Create a Database Migration private connection.

```bash
gcloud database-migration private-connections create PRIVATE_CONNECTION --display-name
gcloud database-migration private-connections create my-private-connection --region=us-central1 --display-name=my-private-connection --vpc=vpc-example --subnet=10.0.0.0/29 To create a private connection with PSC Interface called 'my-privateConnection', run: $ gcloud database-migration private-connections create my-private-connection --location=us-central1 --display-name=my-private-connection --network-attachment=network-attachment-example To use a private connection, all migrations and connection profiles that use this configuration must be in the same region.
```

- `--display-name`: A user-friendly name for the private connection. The display name can include…
- `--region`: The Cloud region for the private_connection. To set the `region` attribute: *…
- `--vpc`: ID of the vpc or fully qualified identifier for the vpc. To set the `vpc`…
- `--subnet`: A free subnet for peering. (CIDR of /29).
- `--network-attachment`: Full URI of the network attachment that datastream will connect to.For…

Flags: `--endpoint-mode`, `--labels`, `--reserved-public-ip`, `--reserved-public-ip-nat-ips-count`, `--skip-validation`, `--validate-only` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete a Database Migration private connection.

```bash
gcloud database-migration private-connections delete PRIVATE_CONNECTION
gcloud database-migration private-connections delete my-private-connection --region=us-central1
```

- `--region`: The Cloud region for the private_connection. To set the `region` attribute: *…

Flags: `--endpoint-mode` (+1 more: `--help`)

### `describe`

Show details about a database migration private connection.

```bash
gcloud database-migration private-connections describe PRIVATE_CONNECTION
gcloud database-migration private-connections describe my-private-connection --region=us-central1
```

- `--region`: The name of the region. To set the `region` attribute: * provide the argument…

Flags: `--endpoint-mode`

### `list`

List private connections.

```bash
gcloud database-migration private-connections list --region
gcloud database-migration private-connections list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
