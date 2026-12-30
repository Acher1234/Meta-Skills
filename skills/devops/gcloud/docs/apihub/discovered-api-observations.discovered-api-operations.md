# `gcloud apihub discovered-api-observations discovered-api-operations`

Manage Discovered Api Operation resources. Back to [index](index.md).

### `describe`

Describe a Discovered Api Operation.

```bash
gcloud apihub discovered-api-observations discovered-api-operations describe DISCOVERED_API_OPERATION
gcloud apihub discovered-api-observations discovered-api-operations describe my-operation --discovered-api-observation=my-observation --project=my-project --location=us-central1
```

- `--location`: The location id of the discoveredApiOperation resource. To set the `location`…
- `--discovered-api-observation`: The discoveredApiObservation id of the discoveredApiOperation resource. To set…

### `list`

List Discovered Api Operations.

```bash
gcloud apihub discovered-api-observations discovered-api-operations list --discovered-api-observation
gcloud apihub discovered-api-observations discovered-api-operations list --discovered-api-observation=my-observation --project=my-project --location=us-central1
```

- `--discovered-api-observation`: ID of the discoveredApiObservation or fully qualified identifier for the…
- `--location`: The location id of the discoveredApiObservation resource. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
