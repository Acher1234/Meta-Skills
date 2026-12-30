# `gcloud compute vpn-tunnels`

Read and manipulate Compute Engine VPN tunnels. Back to [index](index.md).

### `create`  ⚠️ write

Create a VPN tunnel.

```bash
gcloud compute vpn-tunnels create NAME (--peer-address \| --peer-external-gateway \| --peer-gcp-gateway \| --peer-gcp-gateway-region) --shared-secret (--target-vpn-gateway \| --target-vpn-gateway-region \| --vpn-gateway \| --vpn-gateway-region)
```

- `--peer-address`: Valid IPV4 address representing the remote tunnel endpoint, the peer address…
- `--peer-external-gateway`: Peer side external VPN gateway representing the remote tunnel endpoint, this…
- `--peer-gcp-gateway`: Reference to the peer side Highly Available VPN gateway.
- `--peer-gcp-gateway-region`: Region of the VPN Gateway to operate on. Should be the same as region, if not…
- `--shared-secret`: Shared secret consisting of printable characters. Valid arguments match the…

Flags: `--description`, `--ike-version`, `--interface`, `--local-traffic-selector`, `--peer-external-gateway-interface`, `--phase1-dh`, `--phase1-encryption`, `--phase1-integrity`, `--phase1-prf`, `--phase2-encryption`, `--phase2-integrity`, `--phase2-pfs`, `--region`, `--remote-traffic-selector`, `--resource-manager-tags`, `--router`, `--router-region`, `--target-vpn-gateway`, `--target-vpn-gateway-region`, `--vpn-gateway` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete VPN tunnels.

```bash
gcloud compute vpn-tunnels delete NAME …
```

- `--region`: Region of the VPN Tunnels to delete. If not specified, you might be prompted…

### `describe`

Describe a Compute Engine VPN tunnel.

```bash
gcloud compute vpn-tunnels describe NAME
```

- `--region`: Region of the VPN Tunnel to describe. If not specified, you might be prompted…

### `list`

List Google Compute Engine VPN tunnels.

```bash
gcloud compute vpn-tunnels list [NAME …]
gcloud compute vpn-tunnels list
gcloud compute vpn-tunnels list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`
