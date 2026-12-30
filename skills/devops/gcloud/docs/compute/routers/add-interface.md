# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `add-interface`  ⚠️ write

Add an interface to a Compute Engine router.

```bash
gcloud compute routers add-interface NAME --interface-name
gcloud compute routers add-interface my-router --interface-name=my-interface --vpn-tunnel=my-vpn-tunnel --ip-address=169.254.1.1 --mask-length=30 --region=us-central1
```

- `--interface-name`: The name of the interface being added.
- `--region`: Region of the router to update. If not specified, you might be prompted to…
- `--vpn-tunnel`: Name or URI of the Cloud VPN tunnel associated with the router interface being…
- `--ip-address`: The link local (IPv4) or ULA (IPv6) address of the router for this interface.
- `--mask-length`: The subnet mask for the IP range of the interface. The interface IP address…

Flags: `--interconnect-attachment`, `--interconnect-attachment-region`, `--ip-version`, `--redundant-interface`, `--subnetwork`, `--subnetwork-region`, `--vpn-tunnel-region`
