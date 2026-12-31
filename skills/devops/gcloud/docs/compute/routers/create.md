# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `create`  ⚠️ write

Create a Compute Engine router.

```bash
gcloud compute routers create NAME (--ncc-gateway \| --network)
gcloud compute routers create my-router --network=my-network --region=us-central1 --asn=65001
```

- `--ncc-gateway`: The NCC Gateway URI for this router.
- `--network`: VPC network that the Cloud Router manages BGP sessions and dynamic routing…
- `--region`: Region of the router to create. If not specified, you might be prompted to…
- `--asn`: The optional BGP autonomous system number (ASN) for this router. Must be a…

Flags: `--advertisement-mode`, `--async`, `--bgp-identifier-range`, `--description`, `--encrypted-interconnect-router`, `--keepalive-interval`, `--resource-manager-tags`, `--set-advertisement-groups`, `--set-advertisement-ranges`
