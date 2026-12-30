# `gcloud datastream private-connections`

Manage Datastream private connections. Back to [index](index.md).

### `create`  ⚠️ write

Create a Datastream private connection.

```bash
gcloud datastream private-connections create PRIVATE_CONNECTION --display-name
gcloud datastream private-connections create my-privateConnection --location=us-central1 --display-name=my-privateConnection --vpc=vpc-example --subnet=10.0.0.0/29
gcloud datastream private-connections create my-privateConnection --location=us-central1 --display-name=my-privateConnection --network-attachment=network-attachment-example
```

- `--display-name`: Friendly name for the private connection.
- `--location`: The Cloud location for the private_connection. To set the `location`…
- `--vpc`: ID of the vpc or fully qualified identifier for the vpc. To set the `vpc`…
- `--subnet`: A free subnet for peering. (CIDR of /29).
- `--network-attachment`: Full URI of the network attachment that datastream will connect to. For…

Flags: `--endpoint-mode`, `--labels`, `--validate-only`

### `delete`  ⚠️ write

Delete a Datastream private connection.

```bash
gcloud datastream private-connections delete PRIVATE_CONNECTION
gcloud datastream private-connections delete PRIVATE_CONNECTION --location=us-central1 --force
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…
- `--force`: You must set the force to ensure that the private connectivity configuration…

Flags: `--endpoint-mode`

### `describe`

Show details about a Datastream private connection.

```bash
gcloud datastream private-connections describe PRIVATE_CONNECTION
gcloud datastream private-connections describe my-private-connection --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`

### `list`

List private connections.

```bash
gcloud datastream private-connections list --location
gcloud datastream private-connections list --location=us-central1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
