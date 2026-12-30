# `gcloud compute rollout-plans`

Read and manipulate Compute Engine Rollout Plans. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Compute Engine rollout plan.

```bash
gcloud compute rollout-plans create NAME --waves-from-file
gcloud compute rollout-plans create my-rollout-plan --description="rollout plan description" --location-scope=ZONAL --waves-from-file=waves.json
```

- `--waves-from-file`: Path to a YAML or JSON file containing the wave definitions for the rollout…
- `--description`: An optional description of this rollout plan.
- `--location-scope`: The location scope of the rollout plan. _LOCATION_SCOPE_ must be one of:…

### `delete`  ⚠️ write

Delete a Google Compute Engine rollout plan.

```bash
gcloud compute rollout-plans delete NAME
gcloud compute rollout-plans delete my-rollout-plan
```

### `describe`

Describe a rollout plan.

```bash
gcloud compute rollout-plans describe ROLLOUT_PLAN
gcloud compute rollout-plans describe my-rollout-plan
```

### `list`

List Google Compute Engine Rollout Plans.

```bash
gcloud compute rollout-plans list
gcloud compute rollout-plans list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
