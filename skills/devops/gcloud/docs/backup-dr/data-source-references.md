# `gcloud backup-dr data-source-references`

Command group for Backup and DR Data Source References. Back to [index](index.md).

### `describe`

Show details of the data source reference.

```bash
gcloud backup-dr data-source-references describe DATA_SOURCE_REFERENCE
gcloud backup-dr data-source-references describe DATA_SOURCE_REFERENCE
```

- `--location`: Location ID of the resource. To set the `location` attribute: * provide the…

### `fetch-for-resource-type`

Fetch Data Source References for a given resource type and location.

```bash
gcloud backup-dr data-source-references fetch-for-resource-type RESOURCE_TYPE --location
gcloud backup-dr data-source-references fetch-for-resource-type sqladmin.googleapis.com/Instance --location="us-central1" --project="test-project"
```

- `--location`: Location for which data source references should be fetched.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list`

List Backup and DR data source references.

```bash
gcloud backup-dr data-source-references list
gcloud backup-dr data-source-references list
gcloud backup-dr data-source-references list --location=my-location
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
