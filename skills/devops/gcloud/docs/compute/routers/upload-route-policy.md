# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `upload-route-policy`  ⚠️ write

Upload a route policy into a Compute Engine router.

```bash
gcloud compute routers upload-route-policy NAME --file-name
gcloud compute routers upload-route-policy my-router --region=us-central1 --policy-name=my-import-policy --file-name=my-import-policy.yaml"
```

- `--file-name`: Local path to the file defining the policy
- `--region`: Region of the router to upload. If not specified, you might be prompted to…
- `--policy-name`: Name of the route policy to add/replace.

Flags: `--file-format`
