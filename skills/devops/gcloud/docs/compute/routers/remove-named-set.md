# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `remove-named-set`  ⚠️ write

Remove a named set from a Compute Engine router.

```bash
gcloud compute routers remove-named-set NAME --set-name
gcloud compute routers remove-named-set my-router --region=us-central1 --set-name=my-set
```

- `--set-name`: Name of the named set to be removed.
- `--region`: Region of the router to update. If not specified, you might be prompted to…
