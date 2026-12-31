# `gcloud datastream routes`

Manage Datastream routes. Back to [index](index.md).

### `create`  ⚠️ write

Create a Datastream private connection route.

```bash
gcloud datastream routes create ROUTE --destination-address --display-name
gcloud datastream routes create my-route --location=us-central1 --private-connection=private-connection --display-name=my-display-name --destination-address=addr.path.to.somewhere --destination-port=33665
```

- `--display-name`: Friendly name for the route.
- `--destination-address`: Destination address for connection.
- `--location`: The Cloud location for the route. To set the `location` attribute: * provide…
- `--private-connection`: The private connection of the route. To set the `private-connection`…
- `--destination-port`: Destination port for connection.

Flags: `--endpoint-mode`, `--labels`

### `delete`  ⚠️ write

Delete a Datastream private connection route.

```bash
gcloud datastream routes delete ROUTE
gcloud datastream routes delete ROUTE --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`, `--private-connection`

### `describe`

Show details about the route.

```bash
gcloud datastream routes describe ROUTE
gcloud datastream routes describe my-route --private-connection=pc --location=us-central1
```

- `--location`: The location of the resources. To set the `location` attribute: * provide the…
- `--private-connection`: The private connection name. To set the `private-connection` attribute: *…

Flags: `--endpoint-mode`

### `list`

List Datastream routes.

```bash
gcloud datastream routes list --private-connection
gcloud datastream routes list --private-connection=pc --location=us-central1
```

- `--private-connection`: ID of the private_connection or fully qualified identifier for the…
- `--location`: The location of the resources. To set the `location` attribute: * provide the…

Flags: `--endpoint-mode`, `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
