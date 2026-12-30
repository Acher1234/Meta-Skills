# `gcloud compute org-security-policies rules`

Read and manipulate Compute Engine organization security policy rules. Back to [index](index.md).

### `add-preconfig-waf-exclusion`  ⚠️ write

Add an exclusion configuration for preconfigured WAF evaluation into a security policy rule.

```bash
gcloud compute org-security-policies rules add-preconfig-waf-exclusion PRIORITY --security-policy --target-rule-set
```

- `--security-policy`: Short name or numeric ID of the organization security policy into which the…
- `--target-rule-set`: Target WAF rule set where the request field exclusions being added would…

Flags: `--organization`, `--request-body-to-exclude`, `--request-cookie-to-exclude`, `--request-header-to-exclude`, `--request-query-param-to-exclude`, `--request-uri-to-exclude`, `--target-rule-ids`

### `create`  ⚠️ write

Create a Compute Engine organizationsecurity policy rule.

```bash
gcloud compute org-security-policies rules create PRIORITY --action --security-policy
gcloud compute org-security-policies rules create 10 --security-policy=123456789 --action=allow
```

- `--security-policy`: Short name or numeric ID of the existing organization security policy into…
- `--action`: Action to take if the request matches the match condition. _ACTION_ must be…

Flags: `--cloud-armor`, `--description`, `--dest-ip-ranges`, `--direction`, `--enable-logging`, `--expression`, `--layer4-configs`, `--organization`, `--preview`, `--src-ip-ranges`, `--target-resources`, `--target-service-accounts`

### `delete`  ⚠️ write

Delete a Compute Engine organization security policy rule.

```bash
gcloud compute org-security-policies rules delete PRIORITY --security-policy
gcloud compute org-security-policies rules delete 10 --security-policy=123456789
```

- `--security-policy`: Short name or numeric ID of the organization security policy from which the…

Flags: `--organization`

### `describe`

Describe a Compute Engine organization security policy rule.

```bash
gcloud compute org-security-policies rules describe PRIORITY --security-policy
gcloud compute org-security-policies rules describe 10 --security-policy=123456789
```

- `--security-policy`: Short name or numeric ID of the organization security policy that contains the…

Flags: `--organization`

### `remove-preconfig-waf-exclusion`  ⚠️ write

Remove an exclusion configuration for preconfigured WAF evaluation from a security policy rule.

```bash
gcloud compute org-security-policies rules remove-preconfig-waf-exclusion PRIORITY --security-policy --target-rule-set
```

- `--security-policy`: Short name or numeric ID of the organization security policy containing the…
- `--target-rule-set`: Target WAF rule set from where to remove the request field exclusions. This,…

Flags: `--organization`, `--request-body-to-exclude`, `--request-cookie-to-exclude`, `--request-header-to-exclude`, `--request-query-param-to-exclude`, `--request-uri-to-exclude`, `--target-rule-ids`

### `update`  ⚠️ write

Update a Compute Engine security policy rule.

```bash
gcloud compute org-security-policies rules update PRIORITY --security-policy
gcloud compute org-security-policies rules update 10 --security-policy=123456789 --action=allow
```

- `--security-policy`: Short name or numeric ID of the organization security policy containing the…
- `--action`: Action to take if the request matches the match condition. _ACTION_ must be…

Flags: `--cloud-armor`, `--description`, `--dest-ip-ranges`, `--direction`, `--enable-logging`, `--expression`, `--layer4-configs`, `--new-priority`, `--organization`, `--preview`, `--src-ip-ranges`, `--target-resources`, `--target-service-accounts`
