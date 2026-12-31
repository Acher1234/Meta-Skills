# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `update-interface`  ⚠️ write

Update an interface on a Compute Engine router.

```bash
gcloud compute routers update-interface NAME --interface-name
gcloud compute routers update-interface my-router --interface-name=my-interface --ip-address=169.254.1.5 --mask-length=30 --region=us-central1
```

- `--interface-name`: The name of the interface being updated.
- `--region`: Region of the router to update. If not specified, you might be prompted to…
- `--ip-address`: The link local (IPv4) or ULA (IPv6) address of the router for this interface.
- `--mask-length`: The subnet mask for the IP range of the interface. The interface IP address…

Flags: `--interconnect-attachment`, `--interconnect-attachment-region`, `--ip-version`, `--vpn-tunnel`, `--vpn-tunnel-region`
