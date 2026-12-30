# `gcloud observability settings`

Manage Observability settings. Back to [index](index.md).

### `describe`

Show details of Observability settings on a resource.

```bash
gcloud observability settings describe --location
gcloud observability settings describe --project=sample-project --location=global
gcloud observability settings describe --folder=FOLDER_ID --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--folder`: The id of the folder To set the `folder` attribute: * provide the argument…

Flags: `--organization`

### `update`  ⚠️ write

Update Observability settings configured on a project, folder, or organization.

```bash
gcloud observability settings update --location
gcloud observability settings update --project=sample-project --location=global --update-mask=default_storage_location --default-storage-location="us"
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--update-mask`: Comma-separated string containing list of fields to be updated.
- `--default-storage-location`: Updated default storage location.

Flags: `--async`, `--folder`, `--kms-key-name`, `--organization`
