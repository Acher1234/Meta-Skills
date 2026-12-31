# `gcloud apphub discovered-services`

Manage App Hub Discovered Services. Back to [index](index.md).

### `describe`

Describe an Apphub discovered service.

```bash
gcloud apphub discovered-services describe DISCOVERED_SERVICE
gcloud apphub discovered-services describe my-discovered-service --location=us-east1
```

- `--location`: The Cloud location for the discoveredService. To set the `location` attribute:…

### `list`

List Apphub discovered services.

```bash
gcloud apphub discovered-services list --location
gcloud apphub discovered-services list --location=us-east1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `lookup`

Lookup an Apphub discovered service with URI.

```bash
gcloud apphub discovered-services lookup --location --uri
gcloud apphub discovered-services lookup --location=us-east1 --uri=my-service-uri
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--uri`: Google Cloud Platform resource URI to look up service for.
