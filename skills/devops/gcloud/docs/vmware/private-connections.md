# `gcloud vmware private-connections`

Manage Private Connections in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Cloud Private Connection.

```bash
gcloud vmware private-connections create PRIVATE_CONNECTION --service-project --type --vmware-engine-network
gcloud compute networks peerings list --network=my-vpc --project=my-project
gcloud vmware private-connections create my-private-connection --location=us-west1 --project=my-project --vmware-engine-network=us-west1-default --description="A short description for the new private connection" --routing-mode=REGIONAL --service-project=td096d594ece09650-tp --type=PRIVATE_SERVICE_ACCESS
```

- `--vmware-engine-network`: Resource ID of the legacy VMware Engine network. Provide the…
- `--service-project`: Project ID or project number of the service network.
- `--type`: Type of private connection. _TYPE_ must be one of: *DELL_POWERSCALE*:::…
- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--description`: Text describing the private connection.

Flags: `--async`, `--routing-mode`, `--service-network`

### `delete`

Delete a Google Cloud Private Connection.

```bash
gcloud vmware private-connections delete PRIVATE_CONNECTION
gcloud vmware private-connections delete my-private-connection --location=us-west1 --project=my-project
gcloud vmware private-connections delete my-private-connection
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…

Flags: `--async`

### `describe`

Describe a Google Cloud Private Connection.

```bash
gcloud vmware private-connections describe PRIVATE_CONNECTION
gcloud vmware private-connections describe my-private-connection --location=us-west1 --project=my-project
gcloud vmware private-connections describe my-private-connection
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…

### `list`

List Google Cloud Private Connections.

```bash
gcloud vmware private-connections list
gcloud vmware private-connections list --location=us-west1 --project=my-project --sort-by=~create_time
gcloud vmware private-connections list  --sort-by=~create_time
```

- `--location`: ID of the regional location or fully qualified identifier for the regional…
- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--filter`, `--limit`, `--page-size`, `--uri`

### `update`  ⚠️ write

Update a Google Cloud Private Connection.

```bash
gcloud vmware private-connections update PRIVATE_CONNECTION
gcloud vmware private-connections update my-private-connection --location=us-west1 --project=my-project --description="Updated description for the private connection" --routing-mode=GLOBAL
gcloud vmware private-connections update my-private-connection --description="Updated description for the private connection" --routing-mode=GLOBAL
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--description`: Updated description for this Private Connection.
- `--routing-mode`: Updated routing mode for this Private Connection. _ROUTING_MODE_ must be one…

Flags: `--async`
