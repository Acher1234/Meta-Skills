# `gcloud compute target-vpn-gateways`

Read and manipulate classic VPN gateways. Back to [index](index.md).

### `create`  ⚠️ write

Create a Cloud VPN Classic Target VPN Gateway.

```bash
gcloud compute target-vpn-gateways create NAME --network
```

- `--network`: A reference to a network in this project to contain the VPN Gateway.
- `--region`: Region of the Target VPN Gateway to create. If not specified, you might be…

Flags: `--description`, `--resource-manager-tags`

### `delete`  ⚠️ write

Delete Cloud VPN Classic Target VPN Gateways.

```bash
gcloud compute target-vpn-gateways delete NAME …
```

- `--region`: Region of the Target VPN Gateways to delete. If not specified, you might be…

### `describe`

Describe a Compute Engine Cloud VPN Classic Target VPN Gateway.

```bash
gcloud compute target-vpn-gateways describe NAME
```

- `--region`: Region of the Target VPN Gateway to describe. If not specified, you might be…

### `list`

List Google Compute Engine Cloud VPN Classic Target VPN Gateways.

```bash
gcloud compute target-vpn-gateways list [NAME …]
gcloud compute target-vpn-gateways list
gcloud compute target-vpn-gateways list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`
