# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `update`  ⚠️ write

Update a Compute Engine router.

```bash
gcloud compute routers update NAME
gcloud compute routers update my-router --region=us-central1 --advertisement-mode=CUSTOM --set-advertisement-groups=ALL_SUBNETS --set-advertisement-ranges=192.168.10.0/24=my-custom-network
```

- `--region`: Region of the router to update. If not specified, you might be prompted to…
- `--advertisement-mode`: The BGP advertisement mode for this router, which determines how routes are…
- `--set-advertisement-groups`: Comma-separated list of predefined groups of IP ranges to dynamically…
- `--set-advertisement-ranges`: Comma-separated list of individual IP ranges, in CIDR format, to dynamically…

Flags: `--asn`, `--async`, `--bgp-identifier-range`, `--keepalive-interval` (+4 more: `--help`)
