# `gcloud compute instances network-interfaces`

Read and manipulate Compute Engine instance network interfaces. Back to [index](index.md).

### `add`  ⚠️ write

Add a Dynamic Network Interface to a Compute Engine instance.

```bash
gcloud compute instances network-interfaces add INSTANCE_NAME
gcloud compute instances network-interfaces add instance-name --parent-nic-name=nic1 --vlan=2
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…
- `--parent-nic-name`: Name of the parent network interface of a dynamic network interface.
- `--vlan`: VLAN tag of a dynamic network interface, must be an integer in the range from…

Flags: `--address`, `--aliases`, `--external-ipv6-address`, `--external-ipv6-prefix-length`, `--igmp-query`, `--internal-ipv6-address`, `--internal-ipv6-prefix-length`, `--ipv6-network-tier`, `--network`, `--network-attachment`, `--network-tier`, `--private-network-ip`, `--service-class-id`, `--stack-type`, `--subnetwork` (+1 more: `--help`)

### `delete`  ⚠️ write

Delete a Dynamic Network Interface from a Compute Engine instance.

```bash
gcloud compute instances network-interfaces delete INSTANCE_NAME --network-interface
gcloud compute instances network-interfaces delete instance-name --network-interface=nic1.2
```

- `--network-interface`: The name of the network interface to delete, e.g. nic1.2
- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

### `get-effective-firewalls`

Get the effective firewalls for a Compute Engine virtual machine network interface.

```bash
gcloud compute instances network-interfaces get-effective-firewalls INSTANCE_NAME [NAME …]
gcloud compute instances network-interfaces get-effective-firewalls example-instance
gcloud compute instances network-interfaces get-effective-firewalls example-instance --format="table( type, firewall_policy_name, rule_type, priority, action, direction, ip_ranges.list():label=IP_RANGES, target_svc_acct, enableLogging, description, name, disabled, target_tags, src_svc_acct, src_tags, ruleTupleCount, targetResources:label=TARGET_RESOURCES)"
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

Flags: `--filter`, `--limit`, `--network-interface`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a Compute Engine virtual machine network interface.

```bash
gcloud compute instances network-interfaces update INSTANCE_NAME
```

- `--zone`: Zone of the instance to operate on. If not specified, you might be prompted to…

Flags: `--aliases`, `--external-ipv6-address`, `--external-ipv6-prefix-length`, `--igmp-query`, `--internal-ipv6-address`, `--internal-ipv6-prefix-length`, `--ipv6-network-tier`, `--network`, `--network-interface`, `--private-network-ip`, `--security-policy`, `--security-policy-region`, `--stack-type`, `--subnetwork`
