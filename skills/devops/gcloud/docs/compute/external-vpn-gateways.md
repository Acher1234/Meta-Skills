# `gcloud compute external-vpn-gateways`

List, create, delete and update External VPN Gateways. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Compute Engine external VPN gateway.

```bash
gcloud compute external-vpn-gateways create NAME --interfaces
gcloud compute external-vpn-gateways create my-external-gateway --interfaces=0=8.9.9.9
```

- `--interfaces`: Map of interfaces from interface ID to interface IP address for the External…

Flags: `--description`, `--resource-manager-tags`

### `delete`  ⚠️ write

Delete a Compute Engine external VPN gateway.

```bash
gcloud compute external-vpn-gateways delete NAME …
gcloud compute external-vpn-gateways delete my-external-gateway
```

### `describe`

Describe a Compute Engine external VPN gateway.

```bash
gcloud compute external-vpn-gateways describe NAME
gcloud compute external-vpn-gateways describe my-external-gateway
```

### `list`

List Google Compute Engine external VPN gateways.

```bash
gcloud compute external-vpn-gateways list
gcloud compute external-vpn-gateways list
gcloud compute external-vpn-gateways list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `test-iam-permissions`

Test IAM permissions for a Compute Engine external VPN gateway.

```bash
gcloud compute external-vpn-gateways test-iam-permissions NAME --permissions
gcloud compute external-vpn-gateways test-iam-permissions my-external-gateway --permissions=compute.externalVpnGateways.setLabels
```

- `--permissions`: Set of permissions to check for the resource.

### `update`  ⚠️ write

Update a Compute Engine external VPN gateway.

```bash
gcloud compute external-vpn-gateways update NAME
gcloud compute external-vpn-gateways update my-external-gateway                 --update-labels=k0=value1,k1=value2
```

- `--update-labels`: List of label KEY=VALUE pairs to update. If a label exists, its value is…

Flags:  (+2 more: `--help`)
