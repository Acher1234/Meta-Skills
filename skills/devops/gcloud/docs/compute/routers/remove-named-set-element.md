# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `remove-named-set-element`  ⚠️ write

Remove an element from a named set of a Compute Engine router.

```bash
gcloud compute routers remove-named-set-element NAME --set-element --set-name
gcloud compute routers remove-named-set-element my-router --region=us-central1 --set-name=my-set --set-element='10.0.0.0/8'
```

- `--set-name`: Name of the match set.
- `--set-element`: CEL expression for the element.
- `--region`: Region of the router to update. If not specified, you might be prompted to…
