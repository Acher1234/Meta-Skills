# `gcloud compute networks subnets`

List, describe, and delete, and update Compute Engine subnetworks. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add an IAM policy binding to a Compute Engine subnetwork.

```bash
gcloud compute networks subnets add-iam-policy-binding SUBNETWORK --member --role
gcloud compute networks subnets add-iam-policy-binding my-subnet --region=REGION --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
```

- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `create`  ⚠️ write

Define a subnet for a network in custom subnet mode.

```bash
gcloud compute networks subnets create NAME --network
gcloud compute networks subnets create subnet-1 --network=network-0 --range=10.10.0.0/24 --region=us-central1
```

- `--network`: Virtual Private Cloud (VPC) network to which the subnetwork belongs. This must…
- `--region`: Region of the subnetwork to create. If not specified, you might be prompted to…
- `--range`: The IP space allocated to this subnetwork in CIDR format.

Flags: `--allow-cidr-routes-overlap`, `--description`, `--enable-flow-logs`, `--enable-private-ip-google-access`, `--external-ipv6-prefix`, `--internal-ipv6-prefix`, `--ip-collection`, `--ipv6-access-type`, `--logging-aggregation-interval`, `--logging-filter-expr`, `--logging-flow-sampling`, `--logging-metadata`, `--logging-metadata-fields`, `--private-ipv6-google-access-type`, `--purpose`, `--reserved-internal-range`, `--resolve-subnet-mask`, `--resource-manager-tags`, `--role`, `--secondary-range` (+2 more: `--help`)

### `delete`  ⚠️ write

Delete Google Cloud subnetworks.

```bash
gcloud compute networks subnets delete NAME …
gcloud compute networks subnets delete subnet-1 --region=us-central1
```

- `--region`: Region of the subnetworks to delete. If not specified, you might be prompted…

### `describe`

Describe a Compute Engine subnetwork.

```bash
gcloud compute networks subnets describe NAME
gcloud compute networks subnets describe subnet-1
```

- `--region`: Region of the subnetwork to describe. If not specified, you might be prompted…

Flags: `--view`

### `expand-ip-range`  ⚠️ write

Expand the IP range of a Compute Engine subnetwork.

```bash
gcloud compute networks subnets expand-ip-range NAME --prefix-length
gcloud compute networks subnets expand-ip-range SUBNET --region=us-central1 --prefix-length=16
```

- `--prefix-length`: The new prefix length of the subnet. It must be smaller than the original and…
- `--region`: Region of the subnetwork to operate on. If not specified, you might be…

### `get-iam-policy`

Get the IAM policy for a Compute Engine subnetwork.

```bash
gcloud compute networks subnets get-iam-policy SUBNETWORK
gcloud compute networks subnets get-iam-policy my-subnet --region=REGION
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

List Google Compute Engine subnetworks.

```bash
gcloud compute networks subnets list [NAME …]
gcloud compute networks subnets list
gcloud compute networks subnets list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--network`, `--page-size`, `--regexp`, `--regions`, `--sort-by`, `--view`

### `list-usable`

List Compute Engine subnetworks permitted for use.

```bash
gcloud compute networks subnets list-usable
gcloud compute networks subnets list-usable
gcloud compute networks subnets list-usable --project=HOST_PROJECT_ID --service-project=SERVICE_PROJECT_ID
```

- `--service-project`: The project id or project number in which the subnetwork is intended to be…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `remove-iam-policy-binding`  ⚠️ write

Remove an IAM policy binding from a Compute Engine subnetwork.

```bash
gcloud compute networks subnets remove-iam-policy-binding SUBNETWORK --member --role
gcloud compute networks subnets remove-iam-policy-binding my-subnet --region=REGION --member='user:test-user@gmail.com' --role='roles/compute.securityAdmin'
```

- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine subnetwork.

```bash
gcloud compute networks subnets set-iam-policy SUBNETWORK POLICY_FILE
gcloud compute networks subnets set-iam-policy my-subnet policy.json --region=REGION
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `test-iam-permissions`

Test IAM permissions for a Compute Engine subnetwork.

```bash
gcloud compute networks subnets test-iam-permissions SUBNETWORK --permissions
gcloud compute networks subnets test-iam-permissions my-subnetwork --region=REGION --permissions=compute.subnetworks.get
```

- `--permissions`: Permissions to be tested.
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `update`  ⚠️ write

Updates properties of an existing Compute Engine subnetwork.

```bash
gcloud compute networks subnets update NAME
gcloud compute networks subnets update example-subnet-1 --stack-type=IPV4_IPV6 --ipv6-access-type=EXTERNAL --region=REGION
```

- `--region`: Region of the subnetwork to update. If not specified, you might be prompted to…
- `--stack-type`: The stack type for this subnet. Determines if IPv6 is enabled on the subnet.…
- `--ipv6-access-type`: IPv6 access type can be specified only when the subnet is created, or when the…

Flags: `--allow-cidr-routes-overlap`, `--drain-timeout`, `--enable-flow-logs`, `--enable-private-ip-google-access`, `--external-ipv6-prefix`, `--internal-ipv6-prefix`, `--ip-collection`, `--logging-aggregation-interval`, `--logging-filter-expr`, `--logging-flow-sampling`, `--logging-metadata`, `--logging-metadata-fields`, `--private-ipv6-google-access-type`, `--purpose`, `--role` (+3 more: `--help`)
