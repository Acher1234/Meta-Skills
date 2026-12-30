# `gcloud storage insights inventory-reports details`

Retrieve details of inventory reports. Back to [index](index.md).

### `describe`

Describe inventory reports detail.

```bash
gcloud storage insights inventory-reports details describe REPORT_DETAIL
gcloud storage insights inventory-reports details describe 1234 --location=us-central1 --project=foo --report-config=1234
gcloud storage insights inventory-reports details describe /projects/foo/locations/us-central1/reportConfigs/1234/reportDetails/5678
```

- `--location`: Google Cloud location for the report-detail. To set the `location` attribute:…
- `--report-config`: Report Config ID for the report-detail. To set the `report-config` attribute:…

### `list`

List inventory report details.

```bash
gcloud storage insights inventory-reports details list REPORT_CONFIG
gcloud storage insights inventory-reports details list 1234 --location=us-central1 --project=foo
gcloud storage insights inventory-reports details list /projects/foo/locations/us-central1/reportConfigs/1234
```

- `--location`: Google Cloud location for the report-config. To set the `location` attribute:…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
