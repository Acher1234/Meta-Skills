# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `get-named-set`

Get a named set from a Compute Engine router.

```bash
gcloud compute routers get-named-set NAME --set-name
gcloud compute routers get-named-set my-router --region=us-central1 --set-name=my-set
```

- `--set-name`: Name of the named set to get.
- `--region`: Region of the router to get the named set from. If not specified, you might be…
