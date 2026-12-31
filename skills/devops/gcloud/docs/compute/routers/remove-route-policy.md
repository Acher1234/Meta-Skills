# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `remove-route-policy`  ⚠️ write

Remove a route policy from a Compute Engine router.

```bash
gcloud compute routers remove-route-policy NAME --policy-name
gcloud compute routers remove-route-policy my-router --region=us-central1 --policy-name=my-policy
```

- `--policy-name`: Name of the route policy to be removed.
- `--region`: Region of the router to delete. If not specified, you might be prompted to…
