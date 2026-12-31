# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `remove-bgp-peer`  ⚠️ write

Remove a BGP peer from a Compute Engine router.

```bash
gcloud compute routers remove-bgp-peer NAME (--peer-name \| --peer-names)
```

- `--peer-name`: The name of the peer being removed.
- `--peer-names`: The list of names for peers being removed.
- `--region`: Region of the router to update. If not specified, you might be prompted to…
