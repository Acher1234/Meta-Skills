# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `download-route-policy`

Download a route policy from a Compute Engine router.

```bash
gcloud compute routers download-route-policy NAME --file-name --policy-name
gcloud compute routers download-route-policy my-router --region=us-central1 --policy-name=my-export-policy --file-name=my-export-policy.yaml"
```

- `--policy-name`: Name of the route policy to download.
- `--file-name`: The name of the file to download the route policy config to.
- `--region`: Region of the router to export. If not specified, you might be prompted to…

Flags: `--file-format`
