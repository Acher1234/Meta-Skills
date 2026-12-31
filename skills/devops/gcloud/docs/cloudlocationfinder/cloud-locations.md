# `gcloud cloudlocationfinder cloud-locations`

Manage Cloud Location resources. Back to [index](index.md).

### `describe`

Describe a Cloud Location.

```bash
gcloud cloudlocationfinder cloud-locations describe CLOUD_LOCATION
gcloud cloudlocationfinder cloud-locations describe gcp-us-central1
```

- `--location`: The location id of the cloudLocation resource. To set the `location`…

### `list`

List cloudLocations.

```bash
gcloud cloudlocationfinder cloud-locations list
gcloud cloudlocationfinder cloud-locations list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--uri`

### `search`

Search cloudLocations.

```bash
gcloud cloudlocationfinder cloud-locations search --source-cloud-location
gcloud cloudlocationfinder cloud-locations search --source-cloud-location=aws-us-east-1 --query=display_name="us-east4"
```

- `--source-cloud-location`: ID of the source_cloud_location or fully qualified identifier for the…
- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--query`: Query to use for searching Cloudlocations.

Flags: `--limit`, `--page-size`
