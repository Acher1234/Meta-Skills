# `gcloud monitoring policies`

Manage Cloud Monitoring alerting policies. Back to [index](index.md).

### `create`  ⚠️ write

Create a new alerting policy.

```bash
gcloud monitoring policies create
```

Flags: `--aggregation`, `--combiner`, `--condition-display-name`, `--condition-filter`, `--display-name`, `--documentation`, `--documentation-format`, `--documentation-from-file`, `--duration`, `--enabled`, `--if`, `--notification-channels`, `--policy`, `--policy-from-file`, `--trigger-count`, `--trigger-percent`, `--user-labels`

### `delete`  ⚠️ write

Delete a Cloud Monitoring alerting policy.

```bash
gcloud monitoring policies delete POLICY
```

### `describe`

Describe an alerting policy.

```bash
gcloud monitoring policies describe POLICY
```

### `list`

List alerting policies.

```bash
gcloud monitoring policies list
gcloud monitoring policies list --sort-by user_label.team,display_name
gcloud monitoring policies list --sort-by "-display_name"
```

- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--filter`, `--limit`, `--page-size`, `--uri`

### `migrate`  ⚠️ write

Migrate a Prometheus configuration file to Cloud Monitoring.

```bash
gcloud monitoring policies migrate
```

Flags: `--channels-from-prometheus-alertmanager-yaml`, `--policies-from-prometheus-alert-rules-yaml`

### `update`  ⚠️ write

Updates an alerting policy.

```bash
gcloud monitoring policies update ALERT_POLICY
```

Flags: `--combiner`, `--display-name`, `--documentation`, `--documentation-format`, `--documentation-from-file`, `--enabled`, `--fields`, `--policy`, `--policy-from-file`, `--set-notification-channels` (+6 more: `--help`)
