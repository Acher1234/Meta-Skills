# `gcloud compute rollouts`

Read and manipulate Compute Engine Rollouts. Back to [index](index.md).

### `cancel`  ⚠️ write

Cancel a Google Compute Engine rollout.

```bash
gcloud compute rollouts cancel NAME
gcloud compute rollouts cancel my-rollout
```

Flags: `--rollback`

### `delete`  ⚠️ write

Delete a Google Compute Engine rollout.

```bash
gcloud compute rollouts delete NAME
gcloud compute rollouts delete my-rollout
```

### `describe`

Describe a rollout.

```bash
gcloud compute rollouts describe ROLLOUT
gcloud compute rollouts describe my-rollout
```

### `list`

List Google Compute Engine Rollouts.

```bash
gcloud compute rollouts list
gcloud compute rollouts list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
