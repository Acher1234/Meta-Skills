# `gcloud edge-cloud networking networks`

Manage Distributed Cloud Edge Network networks. Back to [index](index.md).

### `create`  ⚠️ write

Create a Distributed Cloud Edge Network network.

```bash
gcloud edge-cloud networking networks create NETWORK
gcloud edge-cloud networking networks create my-network --location=us-central1 --zone=us-central1-edge-den1 --mtu=9000
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…
- `--mtu`: Maximum transmission unit (MTU) is the size of the largest IP packet that can…

Flags: `--async`, `--description`, `--labels`

### `delete`  ⚠️ write

Delete a Distributed Cloud Edge Network network.

```bash
gcloud edge-cloud networking networks delete NETWORK
gcloud edge-cloud networking networks delete my-network --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

Flags: `--async`

### `describe`

Show details about the Distributed Cloud Edge Network network.

```bash
gcloud edge-cloud networking networks describe NETWORK
gcloud edge-cloud networking networks describe my-network --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…
- `--zone`: The name of the Google Distributed Cloud Edge zone. To set the `zone`…

### `get-status`

Get the status of a specified Distributed Cloud Edge Network network.

```bash
gcloud edge-cloud networking networks get-status NETWORK
gcloud edge-cloud networking networks get-status my-network --location=us-central1 --zone=us-central1-edge-den1
```

- `--location`: The Cloud location for the network. To set the `location` attribute: * provide…
- `--zone`: The zone of the network. To set the `zone` attribute: * provide the argument…

### `list`

List Distributed Cloud Edge Network networks.

```bash
gcloud edge-cloud networking networks list --zone
gcloud edge-cloud networking networks list --location=us-central1 --zone=us-central1-edge-den1
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--location`: The global location name. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
