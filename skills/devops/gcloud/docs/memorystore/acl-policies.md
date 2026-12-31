# `gcloud memorystore acl-policies`

Manage Acl Policy resources. Back to [index](index.md).

### `create`  ⚠️ write

Create aclPolicies.

```bash
gcloud memorystore acl-policies create ACL_POLICY --rules
gcloud memorystore acl-policies create
```

- `--rules`: Required, The ACL rules within the ACL policy. *rule*::: The rule to be…
- `--location`: The location id of the aclPolicy resource. To set the `location` attribute: *…

Flags: `--request-id`

### `delete`  ⚠️ write

Delete aclPolicies.

```bash
gcloud memorystore acl-policies delete ACL_POLICY
gcloud memorystore acl-policies delete
```

- `--location`: The location id of the aclPolicy resource. To set the `location` attribute: *…

Flags: `--async`, `--etag`, `--request-id`

### `describe`

Describe aclPolicies.

```bash
gcloud memorystore acl-policies describe ACL_POLICY
gcloud memorystore acl-policies describe
```

- `--location`: The location id of the aclPolicy resource. To set the `location` attribute: *…

### `list`

List aclPolicies.

```bash
gcloud memorystore acl-policies list --location
gcloud memorystore acl-policies list
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update aclPolicies.

```bash
gcloud memorystore acl-policies update ACL_POLICY
gcloud memorystore acl-policies update
```

- `--location`: The location id of the aclPolicy resource. To set the `location` attribute: *…

Flags: `--async`, `--request-id`, `--rules` (+3 more: `--help`)
