# `gcloud network-connectivity spokes linked-vpn-tunnels`

Manage VPN spokes. Back to [index](index.md).

### `create`  ⚠️ write

Create a new VPN spoke.

```bash
gcloud network-connectivity spokes linked-vpn-tunnels create SPOKE --hub --vpn-tunnels
gcloud network-connectivity spokes linked-vpn-tunnels create my-spoke --hub="https://www.googleapis.com/networkconnectivity/v1/projects/my-project/locations/global/hubs/my-hub" --region=us-central1 --vpn-tunnels=https://www.googleapis.com/compute/v1/projects/my-project/regions/us-central1/vpnTunnels/vpn-tunnel1,https://www.googleapis.com/compute/v1/projects/my-project/regions/us-central1/vpnTunnels/vpn-tunnel2 --site-to-site-data-transfer
```

- `--hub`: Hub that the spoke will attach to. The hub must already exist.
- `--vpn-tunnels`: HA VPN tunnels that the spoke provides connectivity to. The resources must…
- `--region`: The location Id. To set the `region` attribute: * provide the argument `spoke`…
- `--site-to-site-data-transfer`: Whether to enable site-to-site data transfer for this spoke. Data transfer is…

Flags: `--async`, `--description`, `--exclude-export-ranges`, `--exclude-import-ranges`, `--group`, `--include-export-ranges`, `--include-import-ranges`, `--labels`

### `update`  ⚠️ write

Update a VPN spoke.

```bash
gcloud network-connectivity spokes linked-vpn-tunnels update SPOKE
gcloud network-connectivity spokes linked-vpn-tunnels update my-spoke --region=us-central1 --description="new spoke description"
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument `spoke`…
- `--description`: New description of the spoke.

Flags: `--async`, `--exclude-export-ranges`, `--exclude-import-ranges`, `--include-export-ranges`, `--include-import-ranges` (+3 more: `--help`)
