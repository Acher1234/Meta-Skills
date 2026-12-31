# `gcloud compute vpn-gateways`

read and manipulate Highly Available VPN Gateways. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Compute Engine Highly Available VPN gateway.

```bash
gcloud compute vpn-gateways create NAME --network
gcloud compute vpn-gateways create my-vpn-gateway --region=us-central1 --network=default
```

- `--network`: A reference to a network to which the VPN gateway is attached.
- `--region`: Region of the VPN Gateway to create. If not specified, you might be prompted…

Flags: `--description`, `--gateway-ip-version`, `--interconnect-attachments`, `--resource-manager-tags`, `--stack-type`

### `delete`  ⚠️ write

Delete Compute Engine Highly Available VPN Gateways.

```bash
gcloud compute vpn-gateways delete NAME …
gcloud compute vpn-gateways delete my-gateway --region=us-central1
```

- `--region`: Region of the VPN Gateways to delete. If not specified, you might be prompted…

### `describe`

Describe a Compute Engine Highly Available VPN Gateway.

```bash
gcloud compute vpn-gateways describe NAME
gcloud compute vpn-gateways describe my-gateway --region=us-central1
```

- `--region`: Region of the VPN Gateway to describe. If not specified, you might be prompted…

### `get-status`

Get status of a Compute Engine Highly Available VPN Gateway.

```bash
gcloud compute vpn-gateways get-status NAME
gcloud compute vpn-gateways get-status my-gateway --region=us-central1
```

- `--region`: Region of the VPN Gateway to describe. If not specified, you might be prompted…

### `list`

List Google Compute Engine Highly Available VPN Gateways.

```bash
gcloud compute vpn-gateways list [NAME …]
gcloud compute vpn-gateways list
gcloud compute vpn-gateways list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `test-iam-permissions`

Test IAM permissions for a Compute Engine VPN gateway.

```bash
gcloud compute vpn-gateways test-iam-permissions VPN_GATEWAY --permissions
gcloud compute vpn-gateways test-iam-permissions my-vpn-gateway --region=us-central1 --permissions=compute.vpnGateways.get
```

- `--permissions`: Permissions to be tested.
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `update`  ⚠️ write

Update a Compute Engine Highly Available VPN gateway.

```bash
gcloud compute vpn-gateways update NAME
gcloud compute vpn-gateways update my-gateway --region=us-central1                 --update-labels=k0=value1,k1=value2
```

- `--region`: Region of the VPN Gateway to update. If not specified, you might be prompted…
- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags:  (+2 more: `--help`)
