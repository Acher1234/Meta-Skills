# `gcloud monitoring policies conditions`

Manage Cloud Monitoring alerting policy conditions. Back to [index](index.md).

### `create`  ⚠️ write

Create a condition in an alerting policy.

```bash
gcloud monitoring policies conditions create ALERT_POLICY
```

Flags: `--aggregation`, `--condition`, `--condition-display-name`, `--condition-filter`, `--condition-from-file`, `--duration`, `--if`, `--trigger-count`, `--trigger-percent`

### `delete`  ⚠️ write

Delete a condition in an alerting policy.

```bash
gcloud monitoring policies conditions delete CONDITION
```

Flags: `--policy`

### `describe`

Describe a condition in a Cloud Monitoring alerting policy.

```bash
gcloud monitoring policies conditions describe CONDITION
```

Flags: `--policy`

### `update`  ⚠️ write

Update a condition in an alerting policy.

```bash
gcloud monitoring policies conditions update CONDITION
```

Flags: `--display-name`, `--if`, `--policy`, `--trigger-count`, `--trigger-percent`
