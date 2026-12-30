# `gcloud alloydb clusters`

Provide commands for managing AlloyDB clusters. Back to [clusters](../clusters.md).

### `promote`  ⚠️ write

Promote an AlloyDB SECONDARY cluster in a given project and region.

```bash
gcloud alloydb clusters promote CLUSTER --region
gcloud alloydb clusters promote my-cluster --region=us-central1
```

- `--region`: Regional location (e.g. `asia-east1`, `us-east1`). See the full list of…

Flags: `--async`
