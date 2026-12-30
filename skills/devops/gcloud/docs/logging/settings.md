# `gcloud logging settings`

Manages the org settings for the Cloud Logging Logs Router. Back to [index](index.md).

### `describe`

Display the settings for the Cloud Logging Logs Router.

```bash
gcloud logging settings describe
```

Flags: `--billing-account`, `--folder`, `--organization`, `--project`

### `update`  ⚠️ write

Update the settings for the Cloud Logging Logs Router.

```bash
gcloud logging settings update (--folder \| --organization)
```

- `--folder`: Folder to update Logs Router settings for.
- `--organization`: Organization to update Logs Router settings for.

Flags: `--disable-default-sink`, `--kms-key-name`, `--kms-keyring`, `--kms-location`, `--kms-project`, `--storage-location` (+1 more: `--help`)
