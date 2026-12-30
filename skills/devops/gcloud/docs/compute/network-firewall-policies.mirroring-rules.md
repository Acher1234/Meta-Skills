# `gcloud compute network-firewall-policies mirroring-rules`

Read and manipulate Compute Engine packet mirroring rules in network firewall policy. Back to [index](index.md).

### `create`  ⚠️ write

Creates a Compute Engine network firewall policy packet mirroring rule.

```bash
gcloud compute network-firewall-policies mirroring-rules create PRIORITY --action --firewall-policy --global-firewall-policy --layer4-configs
gcloud compute network-firewall-policies mirroring-rules create 10 --firewall-policy=my-policy --action=do_not_mirror --description="example rule" --global-firewall-policy
```

- `--layer4-configs`: Comma-separated list of destination protocols and optional port ranges to…
- `--firewall-policy`: Name of the existing network firewall policy where the new mirroring rule is…
- `--action`: Action to take if the request matches the match condition. _ACTION_ must be…
- `--global-firewall-policy`: Indicate that the targeted network firewall policy operates at the global…
- `--description`: An optional, textual description for the rule.

Flags: `--dest-ip-ranges`, `--direction`, `--disabled`, `--security-profile-group`, `--src-ip-ranges`, `--target-secure-tags`

### `delete`  ⚠️ write

Deletes a Compute Engine network firewall policy packet mirroirng rule.

```bash
gcloud compute network-firewall-policies mirroring-rules delete PRIORITY --firewall-policy --global-firewall-policy
gcloud compute network-firewall-policies mirroring-rules delete 10 --firewall-policy=my-policy --global-firewall-policy
```

- `--firewall-policy`: Name of the network firewall policy containing the mirroring rule to be…
- `--global-firewall-policy`: Indicate that the target network firewall policy operates at the global scope.…

### `describe`

Describes a Compute Engine network firewall policy pakcet mirroring rule.

```bash
gcloud compute network-firewall-policies mirroring-rules describe PRIORITY --firewall-policy --global-firewall-policy
gcloud compute network-firewall-policies mirroring-rules describe 10           --firewall-policy=my-policy --global-firewall-policy
```

- `--firewall-policy`: Name of the network firewall policy containing the mirroring rule to describe…
- `--global-firewall-policy`: Indicate that the specified network firewall policy operates at the global…

### `update`  ⚠️ write

Updates a Compute Engine network firewall policy packet mirroring rule.

```bash
gcloud compute network-firewall-policies mirroring-rules update PRIORITY --firewall-policy --global-firewall-policy
gcloud compute network-firewall-policies mirroring-rules update 10 --firewall-policy=my-policy --action=mirror --description="new example rule"
```

- `--global-firewall-policy`: Indicate that the specified network firewall policy operates at the global…
- `--firewall-policy`: Name of the network firewall policy that contains the mirroring rule to be…
- `--action`: Action to take if the request matches the match condition. _ACTION_ must be…
- `--description`: An optional, textual description for the rule.

Flags: `--dest-ip-ranges`, `--direction`, `--disabled`, `--layer4-configs`, `--new-priority`, `--security-profile-group`, `--src-ip-ranges`, `--target-secure-tags`
