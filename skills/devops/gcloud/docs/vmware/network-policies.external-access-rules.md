# `gcloud vmware network-policies external-access-rules`

Manage VMware Engine external access firewall rules in Google Cloud VMware Engine. Back to [index](index.md).

### `create`  ⚠️ write

Create a VMware Engine external access firewall rule.

```bash
gcloud vmware network-policies external-access-rules create EXTERNAL_ACCESS_RULE --destination-ranges --ip-protocol --priority --source-ranges
gcloud vmware network-policies external-access-rules create my-external-access-rule --network-policy=my-network-policy --priority=1000 --ip-protocol=TCP --source-ranges=34.148.30.114/32 --destination-ranges=projects/sample-project/locations/us-west2-a/privateClouds/my-private-cloud/externalAddresses/my-external-address --source-ports=22,10000-11000 --destination-ports=22 --action=ALLOW --location=us-west2 --project=sample-project
gcloud vmware network-policies external-access-rules create my-external-access-rule --network-policy=my-network-policy --priority=1000 --ip-protocol=TCP --source-ranges=34.148.30.114/32 --destination-ranges=projects/sample-project/locations/us-west2-a/privateClouds/my-private-cloud/externalAddresses/my-external-address --source-ports=22,10000-11000 --destination-ports=22
```

- `--priority`: Priority of this external access rule. Valid values are numbers between 100…
- `--ip-protocol`: Internet protocol covered by the rule. Valid values are TCP, UDP, and ICMP.…
- `--source-ranges`: A list of source IP addresses that the rule applies to. Each entry in the list…
- `--destination-ranges`: A list of destination IP addresses that the rule applies to. Each entry in the…
- `--location`: The resource name of the location. To set the `location` attribute: * provide…

Flags: `--action`, `--async`, `--description`, `--destination-ports`, `--network-policy`, `--source-ports`

### `delete`  ⚠️ write

Delete a VMware Engine external access rule.

```bash
gcloud vmware network-policies external-access-rules delete EXTERNAL_ACCESS_RULE
gcloud vmware network-policies external-access-rules delete my-external-access-rule --location=us-west2 --project=my-project --network-policy=my-network-policy
gcloud vmware network-policies external-access-rules delete my-external-access-rule --network-policy=my-network-policy
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--network-policy`: VMware Engine network policy To set the `network-policy` attribute: * provide…

Flags: `--async`

### `describe`

Describe a VMware Engine external access rule.

```bash
gcloud vmware network-policies external-access-rules describe EXTERNAL_ACCESS_RULE
gcloud vmware network-policies external-access-rules describe my-external-access-rule --network-policy=my-network-policy --location=us-west2 --project=my-project
gcloud vmware network-policies external-access-rules describe my-external-access-rule --network-policy=my-network-policy
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--network-policy`: VMware Engine network policy To set the `network-policy` attribute: * provide…

### `list`

List VMware Engine external access rules.

```bash
gcloud vmware network-policies external-access-rules list --network-policy
gcloud vmware network-policies external-access-rules list --location=us-west2 --project=my-project --network-policy=my-network-policy --sort-by=~create_time
gcloud vmware network-policies external-access-rules list  --sort-by=~create_time --network-policy=my-network-policy
```

- `--network-policy`: ID of the VMware Engine Network Policy or fully qualified identifier for the…
- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--sort-by`: Comma-separated list of resource field key names to sort by. The default order…

Flags: `--filter`, `--limit`, `--page-size`, `--uri`

### `update`  ⚠️ write

Update a VMware Engine network policy.

```bash
gcloud vmware network-policies external-access-rules update EXTERNAL_ACCESS_RULE
gcloud vmware network-policies external-access-rules update my-external-access-rule --network-policy=my-network-policy --action=DENY --location=us-west2 --project=my-project
gcloud vmware network-policies external-access-rules update my-external-access-rule --network-policy=my-network-policy --action=DENY
```

- `--location`: The resource name of the location. To set the `location` attribute: * provide…
- `--network-policy`: VMware Engine network policy To set the `network-policy` attribute: * provide…
- `--action`: Whether the firewall rule allows or denies traffic based on a successful rule…

Flags: `--async`, `--description`, `--destination-ports`, `--destination-ranges`, `--ip-protocol`, `--priority`, `--source-ports`, `--source-ranges`
