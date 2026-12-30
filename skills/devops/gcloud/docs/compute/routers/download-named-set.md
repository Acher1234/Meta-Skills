# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `download-named-set`

Download a named set from a Compute Engine router.

```bash
gcloud compute routers download-named-set NAME --file-name --set-name
gcloud compute routers download-named-set my-router --region=us-central1 --set-name=my-set --file-name=my-set.yaml
```

- `--set-name`: Name of the named set to download.
- `--file-name`: The name of the file to download the named set configuration to.
- `--region`: Region of the router to operate on. If not specified, you might be prompted to…

Flags: `--file-format`
