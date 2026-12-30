# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `add-bgp-peer`  ⚠️ write

Add a BGP peer to a Compute Engine router.

```bash
gcloud compute routers add-bgp-peer NAME --interface --peer-asn --peer-name
gcloud compute routers add-bgp-peer my-router --peer-name=my-bgp-peer --interface=my-interface --peer-asn=65002 --region=us-central1
```

- `--peer-name`: The name of the new BGP peer being added.
- `--interface`: The name of the interface for this BGP peer.
- `--peer-asn`: The BGP autonomous system number (ASN) for this BGP peer. Must be a 16-bit or…
- `--region`: Region of the router to operate on. If not specified, you might be prompted to…

Flags: `--advertised-route-priority`, `--advertisement-mode`, `--async`, `--bfd-min-receive-interval`, `--bfd-min-transmit-interval`, `--bfd-multiplier`, `--bfd-session-initialization-mode`, `--custom-learned-route-priority`, `--enable-ipv4`, `--enable-ipv6`, `--enabled`, `--export-policies`, `--import-policies`, `--instance`, `--instance-zone`, `--ipv4-nexthop-address`, `--ipv6-nexthop-address`, `--md5-authentication-key`, `--peer-ip-address`, `--peer-ipv4-nexthop-address` (+4 more: `--help`)
