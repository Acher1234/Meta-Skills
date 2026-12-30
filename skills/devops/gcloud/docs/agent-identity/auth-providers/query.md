# `gcloud agent-identity auth-providers`

Manage Auth Provider resources. Back to [auth-providers](../auth-providers.md).

### `query`

Query auth providers used by a workload.

```bash
gcloud agent-identity auth-providers query --location --workload-id
gcloud agent-identity auth-providers query --location=us-central1 --project=my-project --workload-id=my-workload
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…
- `--workload-id`: The workload identifier to filter by.

Flags: `--endpoint-mode`
