# `gcloud compute network-firewall-policies rules`

Read and manipulate Compute Engine network firewall policy rules. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Compute Engine network firewall policy rule.

```bash
gcloud compute network-firewall-policies rules create PRIORITY --action --firewall-policy --layer4-configs
gcloud compute network-firewall-policies rules create 10 --firewall-policy=my-policy --action=allow --description="example rule" --global-firewall-policy
gcloud compute network-firewall-policies rules create 10 --firewall-policy=my-policy --action=allow --description="example rule"
```

- `--layer4-configs`: Comma-separated list of destination protocols and ports that the firewall rule…
- `--firewall-policy`: Name of the target network firewall policy for the new rule, such as…
- `--action`: Action to take if the request matches the match condition. _ACTION_ must be…
- `--description`: An optional, textual description for the rule.
- `--global-firewall-policy`: If set, the rule is created in a global network firewall policy rather than a…

Flags: `--dest-address-groups`, `--dest-fqdns`, `--dest-ip-ranges`, `--dest-network-context`, `--dest-region-codes`, `--dest-threat-intelligence`, `--direction`, `--disabled`, `--enable-logging`, `--firewall-policy-region`, `--security-profile-group`, `--src-address-groups`, `--src-fqdns`, `--src-ip-ranges`, `--src-network-context`, `--src-networks`, `--src-region-codes`, `--src-secure-tags`, `--src-threat-intelligence`, `--target-forwarding-rules` (+4 more: `--help`)

### `delete`  ⚠️ write

Deletes a Compute Engine network firewall policy rule.

```bash
gcloud compute network-firewall-policies rules delete PRIORITY --firewall-policy
gcloud compute network-firewall-policies rules delete 10 --firewall-policy=my-policy --global-firewall-policy
gcloud compute network-firewall-policies rules delete 10 --firewall-policy=my-policy           --firewall-policy-region=region-a
```

- `--firewall-policy`: Name of the network firewall policy containing the rule to delete, such as…
- `--global-firewall-policy`: If set, the rule is deleted from a global network firewall policy rather than…
- `--firewall-policy-region`: Google Cloud region of the firewall policy containing the rule (for example,…

### `describe`

Describes a Compute Engine network firewall policy rule.

```bash
gcloud compute network-firewall-policies rules describe PRIORITY --firewall-policy
gcloud compute network-firewall-policies rules describe 10           --firewall-policy=my-policy --global-firewall-policy
gcloud compute network-firewall-policies rules describe 10           --firewall-policy=my-policy --firewall-policy-region=region-a
```

- `--firewall-policy`: Name of the network firewall policy containing the rule to describe, such as…
- `--global-firewall-policy`: If set, the rule to describe is in a global network firewall policy rather…
- `--firewall-policy-region`: Google Cloud region of the firewall policy containing the rule (for example,…

### `update`  ⚠️ write

Updates a Compute Engine network firewall policy rule.

```bash
gcloud compute network-firewall-policies rules update PRIORITY --firewall-policy
gcloud compute network-firewall-policies rules update 10 --firewall-policy=my-policy --action=allow --description="new example rule"
```

- `--firewall-policy`: Name of the network firewall policy containing the rule to update, such as…
- `--action`: Action to take if the request matches the match condition. _ACTION_ must be…
- `--description`: An optional, textual description for the rule.

Flags: `--dest-address-groups`, `--dest-fqdns`, `--dest-ip-ranges`, `--dest-network-context`, `--dest-region-codes`, `--dest-threat-intelligence`, `--direction`, `--disabled`, `--enable-logging`, `--firewall-policy-region`, `--global-firewall-policy`, `--layer4-configs`, `--new-priority`, `--security-profile-group`, `--src-address-groups`, `--src-fqdns`, `--src-ip-ranges`, `--src-network-context`, `--src-networks`, `--src-region-codes` (+7 more: `--help`)
