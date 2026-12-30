# `gcloud compute firewall-policies rules`

Read and manipulate Compute Engine organization firewall policy rules. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Compute Engine firewall policy rule.

```bash
gcloud compute firewall-policies rules create PRIORITY --action --firewall-policy --layer4-configs
gcloud compute firewall-policies rules create 10 --firewall-policy=123456789 --action=allow
```

- `--layer4-configs`: Comma-separated list of destination protocols and optional ports or port…
- `--firewall-policy`: Short name of the firewall policy into which the rule should be inserted.
- `--action`: Action to take if the request matches the match condition. _ACTION_ must be…

Flags: `--description`, `--dest-address-groups`, `--dest-fqdns`, `--dest-ip-ranges`, `--dest-network-context`, `--dest-region-codes`, `--dest-threat-intelligence`, `--direction`, `--disabled`, `--enable-logging`, `--organization`, `--security-profile-group`, `--src-address-groups`, `--src-fqdns`, `--src-ip-ranges`, `--src-network-context`, `--src-networks`, `--src-region-codes`, `--src-secure-tags`, `--src-threat-intelligence` (+4 more: `--help`)

### `delete`  ⚠️ write

Deletes a Compute Engine organization firewall policy rule.

```bash
gcloud compute firewall-policies rules delete PRIORITY --firewall-policy
gcloud compute firewall-policies rules delete 10 --firewall-policy=123456789
```

- `--firewall-policy`: Short name of the firewall policy into which the rule should be deleted.

Flags: `--organization`

### `describe`

Describes a Compute Engine organization firewall policy rule.

```bash
gcloud compute firewall-policies rules describe PRIORITY --firewall-policy
gcloud compute firewall-policies rules describe 10 --firewall-policy=123456789
```

- `--firewall-policy`: Short name of the firewall policy into which the rule should be described.

Flags: `--organization`

### `update`  ⚠️ write

Updates a Compute Engine firewall policy rule.

```bash
gcloud compute firewall-policies rules update PRIORITY --firewall-policy
gcloud compute firewall-policies rules update 10 --firewall-policy=123456789 --action=allow
```

- `--firewall-policy`: Short name of the firewall policy into which the rule should be updated.
- `--action`: Action to take if the request matches the match condition. _ACTION_ must be…

Flags: `--description`, `--dest-address-groups`, `--dest-fqdns`, `--dest-ip-ranges`, `--dest-network-context`, `--dest-region-codes`, `--dest-threat-intelligence`, `--direction`, `--disabled`, `--enable-logging`, `--layer4-configs`, `--new-priority`, `--organization`, `--security-profile-group`, `--src-address-groups`, `--src-fqdns`, `--src-ip-ranges`, `--src-network-context`, `--src-networks`, `--src-region-codes` (+6 more: `--help`)
