# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `remove-interface`  ⚠️ write

Remove an interface from a Compute Engine router.

```bash
gcloud compute routers remove-interface NAME (--interface-name \| --interface-names)
```

- `--interface-name`: The name of the interface being removed.
- `--interface-names`: The list of names for interfaces being removed.
- `--region`: Region of the router to update. If not specified, you might be prompted to…
