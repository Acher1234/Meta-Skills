# `gcloud iap settings`

Manage IAP settings. Back to [index](index.md).

### `get`

Get the setting for an IAP resource.

```bash
gcloud iap settings get
gcloud iap settings get --organization=ORGANIZATION_ID
gcloud iap settings get --folder=FOLDER_ID
```

- `--region`: Region name. Not applicable for `app-engine`. Required when…
- `--organization`: Organization ID.
- `--folder`: Folder ID.

Flags: `--project`, `--resource-type`, `--service`, `--version`

### `set`  ⚠️ write

Set the setting for an IAP resource.

```bash
gcloud iap settings set SETTING_FILE
gcloud iap settings set iap_settings.yaml --organization=ORGANIZATION_ID
gcloud iap settings set iap_settings.yaml --folder=FOLDER_ID
```

- `--region`: Region name. Not applicable for `app-engine`. Required when…
- `--organization`: Organization ID.
- `--folder`: Folder ID.

Flags: `--project`, `--resource-type`, `--service`, `--version`
