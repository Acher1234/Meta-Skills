# `gcloud compute packet-mirrorings`

Manage Compute Engine packet mirroring resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Compute Engine packet mirroring policy.

```bash
gcloud compute packet-mirrorings create NAME --collector-ilb --network
gcloud compute packet-mirrorings create my-pm --network my-network --region us-central1 --mirrored-subnets my-subnet --collector-ilb collector-fr --filter-protocols tcp
gcloud compute packet-mirrorings create my-pm --network my-network --region us-central1 --mirrored-tags t1 --collector-ilb collector-fr --filter-cidr-ranges 11.22.33.44/32
```

- `--network`: Network for this packet mirroring. Only the packets in this network will be…
- `--collector-ilb`: Forwarding rule configured as collector. This must be a regional forwarding…
- `--region`: Region of the packet mirroring to create. Overrides the default…
- `--mirrored-subnets`: List of subnets to be mirrored. You can provide this as the full URL to the…
- `--filter-protocols`: List of IP protocols that apply as filters for packet mirroring traffic. If…

Flags: `--async`, `--description`, `--enable`, `--filter-cidr-ranges`, `--filter-direction`, `--mirrored-instances`, `--mirrored-tags`

### `delete`  ⚠️ write

Delete a Compute Engine packet mirroring policy.

```bash
gcloud compute packet-mirrorings delete NAME …
gcloud compute packet-mirrorings delete pm-1 --region us-central1
```

- `--region`: Region of the packet mirrorings to delete. Overrides the default…

### `describe`

Describe a Compute Engine packet mirroring policy.

```bash
gcloud compute packet-mirrorings describe NAME
gcloud compute packet-mirrorings describe pm-1 --region us-central1
```

- `--region`: Region of the packet mirroring to describe. Overrides the default…

### `list`

List Google Compute Engine packet mirroring policies.

```bash
gcloud compute packet-mirrorings list [NAME …]
gcloud compute packet-mirrorings list
gcloud compute packet-mirrorings list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `test-iam-permissions`

Test IAM permissions for a Compute Engine packet mirroring policy.

```bash
gcloud compute packet-mirrorings test-iam-permissions NAME --permissions
gcloud compute packet-mirrorings test-iam-permissions my-pm --region=us-central1 --permissions=compute.packetMirrorings.get
```

- `--permissions`: The set of permissions to check for the resource.
- `--region`: Region of the packet mirroring to test IAM permissions for. Overrides the…

### `update`  ⚠️ write

Update a Compute Engine packet mirroring policy.

```bash
gcloud compute packet-mirrorings update NAME
gcloud compute packet-mirrorings update my-pm --region us-central1 --clear-mirrored-tags --add-mirrored-subnets subnet-1
gcloud compute packet-mirrorings update my-pm --region us-central1 --collector-ilb new-forwarding-rule
```

- `--region`: Region of the packet mirroring to update. Overrides the default…
- `--clear-mirrored-tags`: If specified, clear the existing tags from the packet mirroring.
- `--add-mirrored-subnets`: List of subnets to add to the packet mirroring.
- `--collector-ilb`: Forwarding rule configured as collector. This must be a regional forwarding…

Flags: `--async`, `--description`, `--enable`, `--filter-direction`, `--set-filter-cidr-ranges`, `--set-filter-protocols`, `--set-mirrored-instances`, `--set-mirrored-subnets`, `--set-mirrored-tags` (+13 more: `--help`)
