# `gcloud compute routers`

List, create, and delete Compute Engine routers. Back to [routers](../routers.md).

### `upload-named-set`  ⚠️ write

Upload a named set into a Compute Engine router.

```bash
gcloud compute routers upload-named-set NAME --file-name
gcloud compute routers upload-named-set my-router --region=us-central1 --file-name=my-set.yaml
```

- `--file-name`: Local path to the file defining the named set
- `--region`: Region of the router to upload the named set to. If not specified, you might…

Flags: `--file-format`, `--set-name`
