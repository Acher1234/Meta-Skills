# `gcloud asset`

Manage the Cloud Asset Inventory. Back to [asset](../asset.md).

### `analyze-move`

Analyzes resource move.

```bash
gcloud asset analyze-move (--destination-folder \| --destination-organization) (--folder \| --project)
gcloud asset analyze-move --project=YOUR_PROJECT_ID --destination-organization=ORGANIZATION_ID
gcloud asset analyze-move --project=YOUR_PROJECT_ID --destination-folder=FOLDER_ID
```

- `--project`: The project ID or number to perform the analysis.
- `--destination-organization`: The destination organization ID to perform the analysis.
- `--destination-folder`: The destination folder ID to perform the analysis.

Flags: `--blockers-only`
