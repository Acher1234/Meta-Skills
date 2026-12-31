# `gcloud compute networks`

List, create, and delete Compute Engine networks. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine network.

```bash
gcloud compute networks create NAME
```

Flags: `--bgp-best-path-selection-mode`, `--bgp-bps-always-compare-med`, `--bgp-bps-inter-region-cost`, `--bgp-routing-mode`, `--description`, `--enable-ula-internal-ipv6`, `--internal-ipv6-range`, `--mtu`, `--network-firewall-policy-enforcement-order`, `--network-profile`, `--range`, `--resource-manager-tags`, `--subnet-mode`

### `delete`  ⚠️ write

Delete Compute Engine networks.

```bash
gcloud compute networks delete NAME …
```

### `describe`

Describe a Compute Engine network.

```bash
gcloud compute networks describe NAME
```

### `get-effective-firewalls`

Get the effective firewalls of a Compute Engine network.

```bash
gcloud compute networks get-effective-firewalls NAME [NAME …]
gcloud compute networks get-effective-firewalls example-network
gcloud compute networks get-effective-firewalls example-network --format="table( type, firewall_policy_name, rule_type, priority, action, direction, ip_ranges.list():label=IP_RANGES, target_svc_acct, enableLogging, description, name, disabled, target_tags, src_svc_acct, src_tags, ruleTupleCount, targetResources:label=TARGET_RESOURCES)"
```

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `list`

List Google Compute Engine networks.

```bash
gcloud compute networks list [NAME …]
gcloud compute networks list
gcloud compute networks list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`

### `update`  ⚠️ write

Update a Compute Engine network.

```bash
gcloud compute networks update NAME
```

Flags: `--async`, `--bgp-best-path-selection-mode`, `--bgp-bps-always-compare-med`, `--bgp-bps-inter-region-cost`, `--bgp-routing-mode`, `--enable-ula-internal-ipv6`, `--internal-ipv6-range`, `--mtu`, `--network-firewall-policy-enforcement-order`, `--switch-to-custom-subnet-mode`
