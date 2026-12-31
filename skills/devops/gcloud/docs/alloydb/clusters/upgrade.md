# `gcloud alloydb clusters`

Provide commands for managing AlloyDB clusters. Back to [clusters](../clusters.md).

### `upgrade`  ⚠️ write

Upgrade an AlloyDB cluster within a given project and region.

```bash
gcloud alloydb clusters upgrade CLUSTER --region --version
gcloud alloydb clusters upgrade my-cluster --region=us-central1 --version=POSTGRES_15
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…
- `--version`: Target database version for the upgrade. _VERSION_ must be one of:…

Flags: `--async`
