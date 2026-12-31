# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `add-named-set`  ⚠️ write

Add an empty named set to a Compute Engine router.

```bash
gcloud compute routers add-named-set NAME --set-name --set-type
gcloud compute routers add-named-set my-router --region=us-central1 --set-name=my-set --set-type=PREFIX
```

- `--set-name`: Name of the named set to add.
- `--set-type`: Type of the set's elements. _SET_TYPE_ must be one of: *COMMUNITY*::: The…
- `--region`: Region of the router to update. If not specified, you might be prompted to…
