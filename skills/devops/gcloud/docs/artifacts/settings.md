# `gcloud artifacts settings`

Manage Artifact Registry project settings. Back to [index](index.md).

### `describe`

List all Artifact Registry project settings.

```bash
gcloud artifacts settings describe
gcloud artifacts settings describe --project=my-package
```

### `disable-upgrade-redirection`  ⚠️ write

Disables redirection from Container Registry to Artifact Registry.

```bash
gcloud artifacts settings disable-upgrade-redirection
gcloud artifacts settings disable-upgrade-redirection --project=my-project
```

### `enable-upgrade-redirection`  ⚠️ write

Enables redirection from Container Registry to Artifact Registry.

```bash
gcloud artifacts settings enable-upgrade-redirection
gcloud artifacts settings enable-upgrade-redirection --project=my-project
```

Flags: `--dry-run`
