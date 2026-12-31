# `gcloud compute health-aggregation-policies`

Manage health aggregation policies. Back to [index](index.md).

### `create`  ⚠️ write

Create a health aggregation policy.

```bash
gcloud compute health-aggregation-policies create HEALTH_AGGREGATION_POLICY
gcloud compute health-aggregation-policies create <HEALTH_AGGREGATION_POLICY_NAME> --region=<REGION> --healthy-percent-threshold 60 --min-healthy-threshold 2 --policy-type=BACKEND_SERVICE_POLICY
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…
- `--healthy-percent-threshold`: Can only be set if the policyType field is BACKEND_SERVICE_POLICY. Specifies…
- `--min-healthy-threshold`: Can only be set if the policyType field is BACKEND_SERVICE_POLICY. Specifies…
- `--policy-type`: Classification type of the health aggregation policy, provided as a string…

Flags: `--async`, `--description`

### `delete`  ⚠️ write

Delete a health aggregation policy.

```bash
gcloud compute health-aggregation-policies delete HEALTH_AGGREGATION_POLICY
gcloud compute health-aggregation-policies delete <HEALTH_AGGREGATION_POLICY_NAME> --region=<REGION>
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

Flags: `--async`

### `describe`

Describe a health aggregation policy.

```bash
gcloud compute health-aggregation-policies describe HEALTH_AGGREGATION_POLICY
gcloud compute health-aggregation-policies describe <HEALTH_AGGREGATION_POLICY_NAME> --region=<REGION>
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `list`

List health aggregation policies.

```bash
gcloud compute health-aggregation-policies list [NAME …]
```

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a health aggregation policy.

```bash
gcloud compute health-aggregation-policies update HEALTH_AGGREGATION_POLICY
gcloud compute health-aggregation-policies update <HEALTH_AGGREGATION_POLICY_NAME> --region=<REGION> --healthy-percent-threshold 60 --min-healthy-threshold 2 \
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…
- `--healthy-percent-threshold`: Can only be set if the policyType field is BACKEND_SERVICE_POLICY. Specifies…
- `--min-healthy-threshold`: Can only be set if the policyType field is BACKEND_SERVICE_POLICY. Specifies…

Flags: `--async`, `--description`
