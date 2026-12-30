# `gcloud edge-cloud zones`

Manage zone operations for Google Distributed Cloud. Back to [index](index.md).

### `describe`

Describe a Google Distributed Cloud zone.

```bash
gcloud edge-cloud zones describe ZONE --location (--organization \| --project)
gcloud edge-cloud zones describe my-zone --location=us-central1 --organization=1234567890
gcloud edge-cloud zones describe another-zone --location=us-central1 --project=my-sample-project
```

- `--location`: Google Cloud Platform location.
- `--organization`: Google Distributed Cloud organization number for the zone.
- `--project`: Google Cloud Platform project ID for the zone.

### `get-iam-policy`

Get IAM policy for a project on the Google Distributed Cloud zone.

```bash
gcloud edge-cloud zones get-iam-policy ZONE
gcloud edge-cloud zones get-iam-policy sample-zone --project=sample-project --location=us-central1
```

- `--location`: The global location name. To set the `location` attribute: * provide the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Google Distributed Cloud zones.

```bash
gcloud edge-cloud zones list --location (--organization \| --project)
gcloud edge-cloud zones list --location=us-central1 --organization=1234567890
gcloud edge-cloud zones list --location=us-central1 --project=my-sample-project
```

- `--location`: Google Cloud Platform location.
- `--organization`: Google Distributed Cloud organization number to list zones for.
- `--project`: Google Cloud Platform project ID to list zones for.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set IAM policy for a project on the Google Distributed Cloud zone.

```bash
gcloud edge-cloud zones set-iam-policy POLICY_FILE --zone
gcloud edge-cloud zones set-iam-policy --project=sample-project --location=us-central1 --zone=sample-zone sample-policy.json
```

- `--zone`: ID of the zone or fully qualified identifier for the zone. To set the `zone`…
- `--location`: The global location name. To set the `location` attribute: * provide the…
