# `gcloud compute network-firewall-policies`

Manage Compute Engine network firewall policies. Back to [index](index.md).

### `clone-rules`  ⚠️ write

Replace the rules of a Compute Engine network firewall policy with rules from another policy.

```bash
gcloud compute network-firewall-policies clone-rules FIREWALL_POLICY --source-firewall-policy
gcloud compute network-firewall-policies clone-rules my-policy --source-firewall-policy=source-policy --global
gcloud compute network-firewall-policies clone-rules my-region-policy           --source-firewall-policy=source-policy           --region=region-a
```

- `--source-firewall-policy`: Name or fully qualified URI of the source network firewall policy from which…
- `--region`: Region of the firewall policy to clone-rules. Overrides the default…
- `--global`: If set, the firewall policy is global.

### `create`  ⚠️ write

Create a Compute Engine Network firewall policy.

```bash
gcloud compute network-firewall-policies create FIREWALL_POLICY
gcloud compute network-firewall-policies create my-policy           --project=test-project           --global
gcloud compute network-firewall-policies create my-region-policy           --project=test-project           --region=my-region
```

- `--region`: Region of the firewall policy to create. Overrides the default…
- `--global`: If set, the firewall policy is global.

Flags: `--description`, `--policy-type`

### `delete`  ⚠️ write

Delete a Compute Engine network firewall policy.

```bash
gcloud compute network-firewall-policies delete FIREWALL_POLICY
gcloud compute network-firewall-policies delete my-policy --global
gcloud compute network-firewall-policies delete my-policy --region=my-region
```

- `--region`: Region of the firewall policy to delete. Overrides the default…
- `--global`: If set, the firewall policy is global.

### `describe`

Describe a Compute Engine network firewall policy.

```bash
gcloud compute network-firewall-policies describe FIREWALL_POLICY
gcloud compute network-firewall-policies describe my-policy --global
gcloud compute network-firewall-policies describe my-policy --region=my-region
```

- `--region`: Region of the firewall policy to get. Overrides the default *compute/region*…
- `--global`: If set, the firewall policy is global.

### `export-rules`  ⚠️ write

Export Compute Engine network firewall policy rules.

```bash
gcloud compute network-firewall-policies export-rules FIREWALL_POLICY
gcloud compute network-firewall-policies export-rules FIREWALL_POLICY --destination=<path-to-file> --global
```

- `--region`: Region of the firewall policy to export-rules. Overrides the default…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…
- `--global`: If set, the firewall policy is global.

### `get-effective-firewalls`

Get the effective firewalls for a network.

```bash
gcloud compute network-firewall-policies get-effective-firewalls --network
gcloud compute network-firewall-policies get-effective-firewalls --network=example-network --region=region-a
gcloud compute network-firewall-policies get-effective-firewalls --network=example-network --region=region-a --format="table( type, firewall_policy_name, rule_type, priority, action, direction, ip_ranges.list():label=IP_RANGES, target_svc_acct, enableLogging, description, name, disabled, target_tags, src_svc_acct, src_tags, ruleTupleCount, targetResources:label=TARGET_RESOURCES)"
```

- `--network`: The network to get the effective firewalls for.
- `--region`: The region to get the effective regional firewalls.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `get-iam-policy`

Get the IAM policy for a Compute Engine network firewall policy.

```bash
gcloud compute network-firewall-policies get-iam-policy FIREWALL_POLICY
gcloud compute network-firewall-policies get-iam-policy my-policy --global
gcloud compute network-firewall-policies get-iam-policy my-policy --region=REGION
```

- `--region`: Region of the firewall policy to get. Overrides the default *compute/region*…
- `--global`: If set, the firewall policy is global.

### `import-rules`  ⚠️ write

Import a Compute Engine network firewall policy rules.

```bash
gcloud compute network-firewall-policies import-rules FIREWALL_POLICY
gcloud compute network-firewall-policies import-rules FIREWALL_POLICY --source=<path-to-file> --global
```

- `--region`: Region of the firewall policy to import-rules. Overrides the default…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…
- `--global`: If set, the firewall policy is global.

### `list`

List Compute Engine network firewall policies.

```bash
gcloud compute network-firewall-policies list [NAME …]
gcloud compute network-firewall-policies list --project=my-project --global
gcloud compute network-firewall-policies list --project=my-project --regions="region-a, region-b"
```

- `--global`: If provided, only global resources are shown.
- `--regions`: If provided, only regional resources are shown. If arguments are provided,…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set the IAM policy binding for a Compute Engine network firewall policy.

```bash
gcloud compute network-firewall-policies set-iam-policy FIREWALL_POLICY POLICY_FILE
gcloud compute network-firewall-policies set-iam-policy my-policy policy.json --global
gcloud compute network-firewall-policies set-iam-policy my-policy policy.json --region=REGION
```

- `--region`: Region of the firewall policy to get. Overrides the default *compute/region*…
- `--global`: If set, the firewall policy is global.

### `test-iam-permissions`

Test IAM permissions for a Compute Engine network firewall policy.

```bash
gcloud compute network-firewall-policies test-iam-permissions FIREWALL_POLICY --permissions
gcloud compute network-firewall-policies test-iam-permissions my-policy --permissions=compute.firewallPolicies.get
```

- `--permissions`: The permissions to test.

### `update`  ⚠️ write

Update a Compute Engine network firewall policy.

```bash
gcloud compute network-firewall-policies update FIREWALL_POLICY
gcloud compute network-firewall-policies update my-policy           --description='New description'           --global
gcloud compute network-firewall-policies update my-policy           --description='New description'           --region=my-region
```

- `--region`: Region of the firewall policy to update. Overrides the default…
- `--description`: An optional, textual description for the network firewall policy.
- `--global`: If set, the firewall policy is global.
