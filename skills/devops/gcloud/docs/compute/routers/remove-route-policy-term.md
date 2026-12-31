# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `remove-route-policy-term`  ⚠️ write

Remove a route policy term of a Compute Engine router.

```bash
gcloud compute routers remove-route-policy-term NAME --policy-name --priority
gcloud compute routers remove-route-policy-term my-router --region=us-central1 --policy-name=my-policy --priority=0
```

- `--policy-name`: Name of the route policy from which the term should be removed.
- `--priority`: Priority order of the term within the route policy, specified as an integer…
- `--region`: Region of the router to remove a route policy term from. If not specified, you…
