# `gcloud compute security-policies rules`

Read and manipulate Compute Engine security policies rules. Back to [index](index.md).

### `add-preconfig-waf-exclusion`  ⚠️ write

Add an exclusion configuration for preconfigured WAF evaluation into a security policy rule.

```bash
gcloud compute security-policies rules add-preconfig-waf-exclusion PRIORITY --target-rule-set
```

- `--target-rule-set`: Target WAF rule set where the request field exclusions being added would…
- `--region`: Region of the security policy to add the exclusion configuration for…

Flags: `--request-body-to-exclude`, `--request-cookie-to-exclude`, `--request-header-to-exclude`, `--request-query-param-to-exclude`, `--request-uri-to-exclude`, `--security-policy`, `--target-rule-ids`

### `create`  ⚠️ write

Create a Compute Engine security policy rule.

```bash
gcloud compute security-policies rules create PRIORITY --action
```

- `--action`: The action to take if the request matches the match condition. _ACTION_ must…
- `--region`: Region of the security policy to add. If not specified, you might be prompted…

Flags: `--ban-duration-sec`, `--ban-threshold-count`, `--ban-threshold-interval-sec`, `--conform-action`, `--description`, `--enforce-on-key`, `--enforce-on-key-configs`, `--enforce-on-key-name`, `--exceed-action`, `--exceed-redirect-target`, `--exceed-redirect-type`, `--expression`, `--network-dest-ip-ranges`, `--network-dest-ports`, `--network-ip-protocols`, `--network-src-asns`, `--network-src-ip-ranges`, `--network-src-ports`, `--network-src-region-codes`, `--network-user-defined-fields` (+10 more: `--help`)

### `delete`  ⚠️ write

Delete Compute Engine security policy rules.

```bash
gcloud compute security-policies rules delete [PRIORITY …]
```

- `--region`: Region of the security policy to delete. If not specified, you might be…

Flags: `--security-policy`

### `describe`

Describe a Compute Engine security policy rule.

```bash
gcloud compute security-policies rules describe PRIORITY
```

- `--region`: Region of the security policy to describe. If not specified, you might be…

Flags: `--security-policy`

### `remove-preconfig-waf-exclusion`  ⚠️ write

Remove an exclusion configuration for preconfigured WAF evaluation from a security policy rule.

```bash
gcloud compute security-policies rules remove-preconfig-waf-exclusion PRIORITY --target-rule-set
```

- `--target-rule-set`: Target WAF rule set from where to remove the request field exclusions. This,…
- `--region`: Region of the security policy to remove the exclusion configuration for…

Flags: `--request-body-to-exclude`, `--request-cookie-to-exclude`, `--request-header-to-exclude`, `--request-query-param-to-exclude`, `--request-uri-to-exclude`, `--security-policy`, `--target-rule-ids`

### `update`  ⚠️ write

Update a Compute Engine security policy rule.

```bash
gcloud compute security-policies rules update PRIORITY
```

- `--region`: Region of the security policy to update. If not specified, you might be…

Flags: `--action`, `--ban-duration-sec`, `--ban-threshold-count`, `--ban-threshold-interval-sec`, `--conform-action`, `--description`, `--enforce-on-key`, `--enforce-on-key-configs`, `--enforce-on-key-name`, `--exceed-action`, `--exceed-redirect-target`, `--exceed-redirect-type`, `--expression`, `--network-dest-ip-ranges`, `--network-dest-ports`, `--network-ip-protocols`, `--network-src-asns`, `--network-src-ip-ranges`, `--network-src-ports`, `--network-src-region-codes` (+11 more: `--help`)
