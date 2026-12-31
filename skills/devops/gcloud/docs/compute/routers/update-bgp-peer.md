# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `update-bgp-peer`  ⚠️ write

Update a BGP peer on a Compute Engine router.

```bash
gcloud compute routers update-bgp-peer NAME --peer-name
gcloud compute routers update-bgp-peer my-router --peer-name=my-bgp-peer --region=us-central1 --advertisement-mode=CUSTOM --set-advertisement-ranges=192.168.20.0/24=peer-subnet
```

- `--peer-name`: The name of the new BGP peer being updated.
- `--region`: Region of the router to operate on. If not specified, you might be prompted to…
- `--advertisement-mode`: The BGP advertisement mode for this peer, which determines how routes are…
- `--set-advertisement-ranges`: Comma-separated list of individual IP ranges, in CIDR format, to dynamically…

Flags: `--advertised-route-priority`, `--async`, `--bfd-min-receive-interval`, `--bfd-min-transmit-interval`, `--bfd-multiplier`, `--bfd-session-initialization-mode`, `--custom-learned-route-priority`, `--enable-ipv4`, `--enable-ipv6`, `--enabled`, `--export-policies`, `--import-policies`, `--interface`, `--ip-address`, `--ipv4-nexthop-address`, `--ipv6-nexthop-address`, `--md5-authentication-key`, `--peer-asn`, `--peer-ip-address`, `--peer-ipv4-nexthop-address` (+10 more: `--help`)
