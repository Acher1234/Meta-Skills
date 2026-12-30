# `gcloud compute routers nats rules`

List, create, update, describe, and delete Cloud NAT Rules. Back to [index](index.md).

### `create`  ⚠️ write

Add a Rule to a Compute Engine NAT.

```bash
gcloud compute routers nats rules create RULE_NUMBER --match --nat --router
gcloud compute routers nats rules create 1 --nat=my-nat --router=my-router --region=us-central1 --match='inIpRange(destination.ip, "203.0.113.0/24")' --source-nat-active-ips=a1
```

- `--nat`: Name of the NAT that contains the Rule
- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--match`: CEL Expression used to identify traffic to which this rule applies. *…
- `--region`: Region of the NAT to create. If not specified, you might be prompted to select…
- `--source-nat-active-ips`: External IP Addresses to use for connections matching this rule. This flag is…

Flags: `--async`, `--source-nat-active-ranges`

### `delete`  ⚠️ write

Delete a Rule in a Compute Engine NAT.

```bash
gcloud compute routers nats rules delete RULE_NUMBER … --nat --router
gcloud compute routers nats rules delete 1 --nat=n1 --router=r1 --region=us-central1
```

- `--nat`: Name of the NAT that contains the Rule
- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--region`: Region of the NAT containing the Rules to delete. If not specified, you might…

### `describe`

Describe a Rule in a Compute Engine NAT.

```bash
gcloud compute routers nats rules describe RULE_NUMBER --nat --router
gcloud compute routers nats rules describe 1 --nat=n1 --router=r1 --region=us-central1
```

- `--nat`: Name of the NAT that contains the Rule
- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--region`: Region of the NAT containing the Rule to describe. If not specified, you might…

### `list`

Lists the NATs on a Compute Engine router.

```bash
gcloud compute routers nats rules list --nat --router
gcloud compute routers nats rules list --nat=n1 --router=r1 --region=us-central1.
```

- `--nat`: Name of the NAT that contains the Rule
- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--region`: Region of the NAT containing the Rules to list. If not specified, you might be…

### `update`  ⚠️ write

Update a Rule in a Compute Engine NAT.

```bash
gcloud compute routers nats rules update RULE_NUMBER --nat --router
gcloud compute routers nats rules update 1 --nat=nat1 --router=my-router --region=us-central1 --source-nat-drain-ips=address-1 --source-nat-active-ips=address-2
```

- `--nat`: Name of the NAT that contains the Rule
- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--region`: Region of the NAT containing the Rule to update. If not specified, you might…
- `--source-nat-drain-ips`: External IP Addresses to drain connections on. These must be external IPs…
- `--source-nat-active-ips`: External IP Addresses to use for connections matching this rule. This flag is…

Flags: `--async`, `--match`, `--source-nat-active-ranges`, `--source-nat-drain-ranges` (+2 more: `--help`)
