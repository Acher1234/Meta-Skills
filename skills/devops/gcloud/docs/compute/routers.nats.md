# `gcloud compute routers nats`

List, create, describe, and delete Cloud NAT. Back to [index](index.md).

### `create`  ⚠️ write

Add a NAT to a Compute Engine router.

```bash
gcloud compute routers nats create NAME --router
gcloud compute routers nats create nat1 --router=my-router --auto-allocate-nat-external-ips --nat-all-subnet-ip-ranges
gcloud compute routers nats create nat1 --router=my-router --nat-external-ip-pool=ip-address1,ip-address2
```

- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--region`: Region of the NAT to create. If not specified, you might be prompted to select…
- `--auto-allocate-nat-external-ips`: Automatically allocate external IP addresses for Cloud NAT
- `--nat-all-subnet-ip-ranges`: Allow all IP ranges of all subnetworks in the region, including primary and…
- `--nat-external-ip-pool`: External IP Addresses to use for Cloud NAT

Flags: `--async`, `--auto-network-tier`, `--enable-dynamic-port-allocation`, `--enable-endpoint-independent-mapping`, `--enable-logging`, `--endpoint-types`, `--icmp-idle-timeout`, `--log-filter`, `--max-ports-per-vm`, `--min-ports-per-vm`, `--nat-custom-subnet-ip-ranges`, `--nat-primary-subnet-ip-ranges`, `--nat64-all-v6-subnet-ip-ranges`, `--nat64-custom-v6-subnet-ip-ranges`, `--rules`, `--tcp-established-idle-timeout`, `--tcp-time-wait-timeout`, `--tcp-transitory-idle-timeout`, `--type`, `--udp-idle-timeout`

### `delete`  ⚠️ write

Remove a NAT from a Compute Engine router.

```bash
gcloud compute routers nats delete NAME … --router
gcloud compute routers nats delete n1 --router=r1 --region=us-central1
```

- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--region`: Region of the NATs to delete. If not specified, you might be prompted to…

### `describe`

Describe a NAT in a Compute Engine router.

```bash
gcloud compute routers nats describe NAME --router
gcloud compute routers nats describe n1 --router=r1 --region=us-central1
```

- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--region`: Region of the NAT to describe. If not specified, you might be prompted to…

### `list`

Lists the NATs on a Compute Engine router.

```bash
gcloud compute routers nats list --router
gcloud compute routers nats list --router=r1 --region=us-central1.
```

- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--region`: Region of the NATs to list. If not specified, you might be prompted to select…

### `update`  ⚠️ write

Update a NAT on a Compute Engine router.

```bash
gcloud compute routers nats update NAME --router
gcloud compute routers nats update nat1 --router=my-router --nat-external-ip-pool=ip-address2,ip-address3 --nat-custom-subnet-ip-ranges=subnet-2,subnet-3:secondary-range-2
gcloud compute routers nats update nat1 --router=my-router --min-ports-per-vm=128
```

- `--router`: Name or URI of the existing Cloud Router that is associated with the Cloud NAT…
- `--region`: Region of the NAT to create. If not specified, you might be prompted to select…
- `--nat-external-ip-pool`: External IP Addresses to use for Cloud NAT
- `--nat-custom-subnet-ip-ranges`: List of subnetwork primary and secondary IP ranges to be allowed to use NAT. *…
- `--min-ports-per-vm`: Minimum ports to be allocated to a VM. If Dynamic Port Allocation is disabled,…

Flags: `--async`, `--auto-allocate-nat-external-ips`, `--auto-network-tier`, `--enable-dynamic-port-allocation`, `--enable-endpoint-independent-mapping`, `--enable-logging`, `--icmp-idle-timeout`, `--log-filter`, `--max-ports-per-vm`, `--nat-all-subnet-ip-ranges`, `--nat-external-drain-ip-pool`, `--nat-primary-subnet-ip-ranges`, `--nat64-all-v6-subnet-ip-ranges`, `--nat64-custom-v6-subnet-ip-ranges`, `--rules`, `--tcp-established-idle-timeout`, `--tcp-time-wait-timeout`, `--tcp-transitory-idle-timeout`, `--udp-idle-timeout` (+10 more: `--help`)
