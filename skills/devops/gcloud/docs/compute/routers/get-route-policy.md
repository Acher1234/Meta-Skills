# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `get-route-policy`

Get a route policy from a Compute Engine router.

```bash
gcloud compute routers get-route-policy NAME --policy-name
gcloud compute routers get-route-policy my-router --region=us-central1 --policy-name=my-policy
```

- `--policy-name`: Name of the route policy to get.
- `--region`: Region of the router to get. If not specified, you might be prompted to select…
