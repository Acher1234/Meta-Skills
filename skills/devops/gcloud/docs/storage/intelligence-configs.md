# `gcloud storage intelligence-configs`

Manage Cloud Storage Intelligence Configurations. Back to [index](index.md).

### `describe`

Describes storage intelligence configuration.

```bash
gcloud storage intelligence-configs describe (--organization \| --project \| --sub-folder)
gcloud storage intelligence-configs describe --sub-folder=123456
```

- `--organization`: Specifies organization id for the storage intelligence config.
- `--project`: Specifies project for the storage intelligence config.
- `--sub-folder`: Specifies sub-folder id for the storage intelligence config.

### `disable`  ⚠️ write

Disables storage intelligence.

```bash
gcloud storage intelligence-configs disable (--organization \| --project \| --sub-folder)
gcloud storage intelligence-configs disable --project=my-project
```

- `--organization`: Specifies organization id for the storage intelligence config.
- `--sub-folder`: Specifies sub-folder id for the storage intelligence config.
- `--project`: Specifies project for the storage intelligence config.

### `enable`  ⚠️ write

Enables storage intelligence.

```bash
gcloud storage intelligence-configs enable (--organization \| --project \| --sub-folder)
gcloud storage intelligence-configs enable --organization=my-org --exclude-bucket-id-regexes="my-bucket-.*"
gcloud storage intelligence-configs enable --sub-folder=123456 --include-locations="us-east1","us-west1"
```

- `--project`: Specifies project for the storage intelligence config.
- `--organization`: Specifies organization id for the storage intelligence config.
- `--sub-folder`: Specifies sub-folder id for the storage intelligence config.
- `--exclude-bucket-id-regexes`: Sets filter for bucket id regexes to exclude. Accepts list of bucket id…
- `--include-locations`: Comma separated list of…

Flags: `--exclude-locations`, `--include-bucket-id-regexes`, `--trial-edition`

### `update`  ⚠️ write

Updates storage intelligence configuration.

```bash
gcloud storage intelligence-configs update (--inherit-from-parent) (--organization \| --project \| --sub-folder)
gcloud storage intelligence-configs update --organization=my-org --include-bucket-id-regexes=my-bucket-.*
gcloud storage intelligence-configs update --sub-folder=123456 --exclude-locations=us-east1,us-west1
```

- `--inherit-from-parent`: Specifies storage intelligence config to be inherited from parent.
- `--project`: Specifies project for the storage intelligence config.
- `--organization`: Specifies organization id for the storage intelligence config.
- `--sub-folder`: Specifies sub-folder id for the storage intelligence config.
- `--include-bucket-id-regexes`: Sets filter for bucket id regexes to include. Accepts list of bucket id…

Flags: `--exclude-bucket-id-regexes`, `--exclude-locations`, `--include-locations`, `--trial-edition`
