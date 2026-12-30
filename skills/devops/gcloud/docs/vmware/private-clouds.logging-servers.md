# `gcloud vmware private-clouds logging-servers`

Manage logging-server in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Cloud VMware Engine logging-server.

```bash
gcloud vmware private-clouds logging-servers create LOGGING_SERVER --hostname --port --protocol --source-type
gcloud vmware private-clouds logging-servers create my-logging-server --location=us-west2-a --project=my-project --private-cloud=my-private-cloud --source-type=ESXI --hostname=192.168.0.30 --protocol=UDP --port=514
gcloud vmware private-clouds logging-servers create my-logging-server --private-cloud=my-private-cloud --source-type=ESXI --hostname=192.168.0.30 --protocol=UDP --port=514
```

- `--source-type`: The type of component that produces logs that will be forwarded to this…
- `--hostname`: Fully-qualified domain name (FQDN) or IP Address of the logging server.
- `--protocol`: Defines possible protocols used to send logs to a logging server. _PROTOCOL_…
- `--port`: Port number at which the logging server receives logs.
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--async`, `--private-cloud`

### `delete`  ⚠️ write

Delete logging-server from a VMware Engine private cloud.

```bash
gcloud vmware private-clouds logging-servers delete LOGGING_SERVER
gcloud vmware private-clouds logging-servers delete my-logging-server --private-cloud=my-private-cloud --location=us-east2-b --project=my-project
gcloud vmware private-clouds logging-servers delete my-logging-server --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

Flags: `--async`

### `describe`

Describe a Google Cloud VMware Engine logging-server.

```bash
gcloud vmware private-clouds logging-servers describe LOGGING_SERVER
gcloud vmware private-clouds logging-servers describe my-logging-server --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds logging-servers describe my-logging-server --private-cloud=my-private-cloud
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…

### `list`

List logging-server in a Google Cloud VMware Engine private cloud.

```bash
gcloud vmware private-clouds logging-servers list --private-cloud
gcloud vmware private-clouds logging-servers list --location=us-west2-a --project=my-project --private-cloud=my-private-cloud
gcloud vmware private-clouds logging-servers list --private-cloud=my-private-cloud
```

- `--private-cloud`: ID of the private cloud or fully qualified identifier for the private cloud.…
- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Google Cloud VMware Engine logging-server.

```bash
gcloud vmware private-clouds logging-servers update LOGGING_SERVER
gcloud vmware private-clouds logging-servers update my-logging-server --location=us-west2-a --project=my-project --private-cloud=my-private-cloud --source-type=ESXI --hostname=192.168.20.15 --protocol=UDP --port=514
gcloud vmware private-clouds logging-servers update my-logging-server --private-cloud=my-private-cloud --source-type=ESXI --hostname=192.168.20.15 --protocol=UDP --port=514
```

- `--location`: Location of the private cloud or cluster. To set the `location` attribute: *…
- `--private-cloud`: VMware Engine private cloud. To set the `private-cloud` attribute: * provide…
- `--source-type`: The type of component that produces logs that will be forwarded to this…
- `--hostname`: Fully-qualified domain name (FQDN) or IP Address of the logging server.
- `--protocol`: Defines possible protocols used to send logs to a logging server. _PROTOCOL_…

Flags: `--async`, `--port`
