# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `list-bgp-routes`

List routes advertised and learned on individual BGP sessions, both pre- and post-policy evaluation.

```bash
gcloud compute routers list-bgp-routes NAME --address-family --peer --route-direction
gcloud compute routers list-bgp-routes my-router --region=us-central1 --address-family=IPV4 --peer=my-bgp-peer --route-direction=INBOUND"
```

- `--address-family`: Limit results to routes learned for this Address Family Identifier.…
- `--peer`: Limit results to routes learned from this peer (name).
- `--route-direction`: Limit results to routes in this direction. _ROUTE_DIRECTION_ must be one of:…
- `--region`: Region of the router to list. If not specified, you might be prompted to…

Flags: `--destination-range`, `--filter`, `--limit`, `--page-size`, `--policy-applied`, `--sort-by`, `--uri`
