# `gcloud compute org-security-policies`

Manage Compute Engine organization security policies. Back to [index](index.md).

### `copy-rules`  ⚠️ write

Replace the rules of a Compute Engine organization security policy with rules from another policy.

```bash
gcloud compute org-security-policies copy-rules SECURITY_POLICY --source-security-policy
gcloud compute org-security-policies copy-rules 123456789 --source-security-policy=987654321
```

- `--source-security-policy`: Numeric policy ID or resource URL of the source organization security policy…

Flags: `--organization`

### `create`  ⚠️ write

Create a Compute Engine organization security policy.

```bash
gcloud compute org-security-policies create (--folder \| --organization)
gcloud compute org-security-policies create --short-name=my-policy --folder=123456789
gcloud compute org-security-policies create --file-name=my-file-name --organization=12345
```

- `--folder`: Folder in which the organization security policy is to be created.
- `--organization`: Organization in which the organization security policy is to be created.
- `--short-name`: A textual name of the security policy.
- `--file-name`: The name of the JSON or YAML file to create a organization security policy…

Flags: `--description`, `--display-name`, `--file-format`, `--type`

### `delete`  ⚠️ write

Delete a Compute Engine organization security policy.

```bash
gcloud compute org-security-policies delete SECURITY_POLICY
gcloud compute org-security-policies delete 123456789
```

Flags: `--organization`

### `describe`

Describe a Compute Engine organization security policy.

```bash
gcloud compute org-security-policies describe SECURITY_POLICY
gcloud compute org-security-policies describe 123456789
```

Flags: `--organization`

### `list`

List Compute Engine organization security policies.

```bash
gcloud compute org-security-policies list [NAME …] (--folder \| --organization)
gcloud compute org-security-policies list --folder=123456789
```

- `--organization`: Google Cloud organization ID in which the security policies are listed (for…
- `--folder`: Numeric Google Cloud Resource Manager folder ID in which organization security…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `list-rules`

List the rules of a Compute Engine organization security policy.

```bash
gcloud compute org-security-policies list-rules SECURITY_POLICY [NAME …]
gcloud compute org-security-policies list-rules 123456789
gcloud compute org-security-policies list-rules list-rules 123456789 --format="table( priority, action, direction, match.config.srcIpRanges.list():label=SRC_RANGES, match.config.destIpRanges.list():label=DEST_RANGES, match.config.layer4Configs.map().org_firewall_rule().list():label=PORT_RANGES, targetServiceAccounts.list():label=TARGET_SVC_ACCT, targetResources:label=TARGET_RESOURCES, ruleTupleCount, enableLogging, description)"
```

Flags: `--filter`, `--limit`, `--organization`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `move`  ⚠️ write

Move a Compute Engine organization security policy.

```bash
gcloud compute org-security-policies move SECURITY_POLICY
gcloud compute org-security-policies move 123456789 --folder=987654321
```

- `--folder`: Folder to which the organization security policy is to be moved.

Flags: `--organization`

### `update`  ⚠️ write

Update a Compute Engine organization security policy.

```bash
gcloud compute org-security-policies update SECURITY_POLICY
gcloud compute org-security-policies update 123456789 --description='New description'
```

- `--description`: An optional, textual description for the organization security policy.

Flags: `--json-custom-content-types`, `--json-parsing`, `--log-level`, `--organization`, `--user-ip-request-headers`
