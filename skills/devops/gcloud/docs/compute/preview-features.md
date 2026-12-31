# `gcloud compute preview-features`

Read and manipulate Compute Engine Preview Features. Back to [index](index.md).

### `describe`

Describe a preview feature.

```bash
gcloud compute preview-features describe PREVIEW_FEATURE
gcloud compute preview-features describe my-preview-feature
```

### `list`

View preview features.

```bash
gcloud compute preview-features list
gcloud compute preview-features list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a preview feature's activation status.

```bash
gcloud compute preview-features update PREVIEW_FEATURE --activation-status (--custom-rollout-plan \| --rollout-plan)
gcloud compute preview-features update alpha-api-access --activation-status=enabled --rollout-plan=fast-rollout
```

- `--custom-rollout-plan`: Resource name of an existing custom rollout plan to apply to the preview…
- `--activation-status`: The activation status of the preview feature. _ACTIVATION_STATUS_ must be one…
- `--rollout-plan`: Use a predefined rollout plan. _ROLLOUT_PLAN_ must be one of: *fast-rollout*,…
