# `gcloud compute firewall-policies`

Manage Compute Engine organization firewall policies. Back to [index](index.md).

### `clone-rules`  ⚠️ write

Replace the rules of a Compute Engine organization firewall policy with rules from another policy.

```bash
gcloud compute firewall-policies clone-rules FIREWALL_POLICY --source-firewall-policy
gcloud compute firewall-policies clone-rules 123456789 --source-firewall-policy=987654321
```

- `--source-firewall-policy`: Numeric ID or resource URL of the source firewall policy from which rules are…

Flags: `--organization`

### `create`  ⚠️ write

Create a Compute Engine organization firewall policy.

```bash
gcloud compute firewall-policies create (--folder \| --organization) --short-name
gcloud compute firewall-policies create --short-name=my-policy --folder=123456789
```

- `--organization`: Organization in which the organization firewall policy is to be created.
- `--short-name`: A textual name of the firewall policy. The name must be 1-63 characters long,…
- `--folder`: Folder in which the organization firewall policy is to be created.

Flags: `--description`

### `delete`  ⚠️ write

Delete a Compute Engine organization firewall policy.

```bash
gcloud compute firewall-policies delete FIREWALL_POLICY
gcloud compute firewall-policies delete 123456789
```

Flags: `--organization`

### `describe`

Describe a Compute Engine organization firewall policy.

```bash
gcloud compute firewall-policies describe FIREWALL_POLICY
gcloud compute firewall-policies describe 123456789
```

Flags: `--organization`

### `export-rules`  ⚠️ write

Export Compute Engine organization firewall policy rules.

```bash
gcloud compute firewall-policies export-rules FIREWALL_POLICY
gcloud compute firewall-policies export-rules FIREWALL_POLICY --destination=<path-to-file> --organization=<organization>
```

- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…
- `--organization`: Organization in which the organization firewall policy rules export from. Must…

### `get-iam-policy`

Get the IAM policy for a Compute Engine organization firewall policy.

```bash
gcloud compute firewall-policies get-iam-policy FIREWALL_POLICY
gcloud compute firewall-policies get-iam-policy my-policy --organization=123456789
gcloud compute firewall-policies get-iam-policy 987654321
```

- `--organization`: Organization ID in which the organization firewall policy is to be described.…

### `import-rules`  ⚠️ write

Import Compute Engine organization firewall policy rules.

```bash
gcloud compute firewall-policies import-rules FIREWALL_POLICY
gcloud compute firewall-policies import-rules FIREWALL_POLICY --source=<path-to-file> --organization=<organization>
```

- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…
- `--organization`: Organization in which the organization firewall policy rules import to. Must…

### `list`

List Compute Engine organization firewall policies.

```bash
gcloud compute firewall-policies list [NAME …] (--folder \| --organization)
gcloud compute firewall-policies list --folder=123456789
```

- `--organization`: Numeric Google Cloud organization ID for which to list hierarchical firewall…
- `--folder`: Numeric ID of the folder from which to list firewall policies. This value must…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `list-rules`

List the rules of a Compute Engine organization firewall policy.

```bash
gcloud compute firewall-policies list-rules FIREWALL_POLICY [NAME …]
gcloud compute firewall-policies list-rules 123456789
gcloud compute firewall-policies list-rules 123456789 --format="table( priority, action, direction, match.srcIpRanges.list():label=SRC_RANGES, match.destIpRanges.list():label=DEST_RANGES, match.layer4Configs.map().org_firewall_rule().list():label=PORT_RANGES, targetServiceAccounts.list():label=TARGET_SVC_ACCT, targetResources:label=TARGET_RESOURCES, ruleTupleCount, enableLogging, description)"
```

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `move`  ⚠️ write

Move a Compute Engine organization firewall policy.

```bash
gcloud compute firewall-policies move FIREWALL_POLICY
gcloud compute firewall-policies move 123456789 --folder=987654321
```

- `--folder`: Folder to which the organization firewall policy is to be moved.

Flags: `--organization`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine organization firewall policy.

```bash
gcloud compute firewall-policies set-iam-policy FIREWALL_POLICY POLICY_FILE
gcloud compute firewall-policies set-iam-policy my-policy policy.json --organization=123456789
gcloud compute firewall-policies set-iam-policy 987654321 policy.json
```

- `--organization`: Organization ID in which the organization firewall policy is to be set. Must…

### `test-iam-permissions`

Test IAM permissions for a Compute Engine organization firewall policy.

```bash
gcloud compute firewall-policies test-iam-permissions FIREWALL_POLICY --permissions
gcloud compute firewall-policies test-iam-permissions my-policy               --organization=123456789               --permissions=compute.firewallPolicies.get
gcloud compute firewall-policies test-iam-permissions 987654321 --permissions=compute.firewallPolicies.get
```

- `--permissions`: The permissions to test.
- `--organization`: Organization ID in which the organization firewall policy is to be described.…

### `update`  ⚠️ write

Update a Compute Engine organization firewall policy.

```bash
gcloud compute firewall-policies update FIREWALL_POLICY
gcloud compute firewall-policies update 123456789 --description='New description'
```

- `--description`: An optional, textual description for the organization security policy.

Flags: `--organization`
