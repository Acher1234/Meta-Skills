# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `add-route-policy`  ⚠️ write

Add an empty route policy to a Compute Engine router.

```bash
gcloud compute routers add-route-policy NAME --policy-name --policy-type
gcloud compute routers add-route-policy my-router --region=us-central1 --policy-name=my-policy --policy-type=IMPORT
```

- `--policy-name`: Name of the route policy to add.
- `--policy-type`: Type of the route policy to add. _POLICY_TYPE_ must be one of: *EXPORT*:::…
- `--region`: Region of the router to update. If not specified, you might be prompted to…
