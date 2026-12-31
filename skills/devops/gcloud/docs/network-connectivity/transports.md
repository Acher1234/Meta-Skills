# `gcloud network-connectivity transports`

Manage Network Connectivity Center transports. Back to [index](index.md).

### `create`  ⚠️ write

Create a transport.

```bash
gcloud network-connectivity transports create TRANSPORT (--activation-key)
gcloud network-connectivity transports create my-cci-aws --bandwidth 1G --profile aws-us-east-1 --remote-account-id 12345 --network default --advertised-routes '10.128.0.0/9'
gcloud network-connectivity transports create my-cci-aws --activation-key ABC1234 --network default
```

- `--activation-key`: Key from the remote provider to establish a connection over the Transport.
- `--region`: Google Cloud region for the transport. Applicable regions are those where…
- `--bandwidth`: Bandwidth of the transport to create. Must be a supported bandwidth on the…
- `--remote-account-id`: Account ID in the remote provider to associate with the generated key.
- `--network`: ID of the network or fully qualified identifier for the network. To set the…

Flags: `--advertised-routes`, `--async`, `--auto-accept`, `--description`, `--hub`, `--labels`, `--psc-routing-enabled`, `--remote-profile`, `--stack-type`

### `delete`  ⚠️ write

Delete a transport.

```bash
gcloud network-connectivity transports delete TRANSPORT
gcloud network-connectivity transports delete mytransport --region=us-east4
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a transport.

```bash
gcloud network-connectivity transports describe TRANSPORT
gcloud network-connectivity transports describe mytransport --region=us-central1
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…

### `list`

List transports.

```bash
gcloud network-connectivity transports list
gcloud network-connectivity transports list --region=us-east4
gcloud network-connectivity transports list
```

- `--region`: The region of the transports to list. Provide "-" to list all transports.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a transport.

```bash
gcloud network-connectivity transports update TRANSPORT
gcloud network-connectivity transports update mytransport --region=us-east4 --description="new description" --advertised-routes="10.0.0.0/8,10.1.0.0/16" --bandwidth=1G
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…
- `--description`: Description of the transport.
- `--advertised-routes`: List of routes to advertise from the VPC `network` toward the provider.
- `--bandwidth`: Bandwidth of the transport to create. Must be a supported bandwidth on the…

Flags: `--async`, `--stack-type` (+3 more: `--help`)
