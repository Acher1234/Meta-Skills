# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `add-named-set-element`  ⚠️ write

Adds an element to an existing named set of a Compute Engine router.

```bash
gcloud compute routers add-named-set-element NAME --new-set-element --set-name
gcloud compute routers add-named-set-element my-router --region=us-central1 --set-name=my-set --new-set-element='10.0.0.0/8'
```

- `--set-name`: Name of the set.
- `--new-set-element`: CEL expression for the element.
- `--region`: Region of the router to update. If not specified, you might be prompted to…
