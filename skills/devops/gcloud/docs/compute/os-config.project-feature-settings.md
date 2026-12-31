# `gcloud compute os-config project-feature-settings`

Manage VM Manager project feature settings. Back to [index](index.md).

### `describe`

Get all VM Manager project feature settings.

```bash
gcloud compute os-config project-feature-settings describe
gcloud compute os-config project-feature-settings describe --project=my-project
```

### `update`  ⚠️ write

Update VM Manager project feature settings.

```bash
gcloud compute os-config project-feature-settings update --patch-and-config-feature-set
gcloud compute os-config project-feature-settings update --project=my-project --patch-and-config-feature-set=full
```

- `--patch-and-config-feature-set`: Feature set level for VM Manager. _PATCH_AND_CONFIG_FEATURE_SET_ must be one…
