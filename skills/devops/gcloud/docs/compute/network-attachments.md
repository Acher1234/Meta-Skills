# `gcloud compute network-attachments`

Manage Compute Engine network attachment resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Compute Engine network attachment.

```bash
gcloud compute network-attachments create NAME --subnets
gcloud compute network-attachments create NETWORK_ATTACHMENT_NAME --region=us-central1 --subnets=MY_SUBNET --connection-preference=ACCEPT_MANUAL --producer-accept-list=PROJECT1,PROJECT2 --producer-reject-list=PROJECT3,PROJECT4
gcloud compute network-attachments create NETWORK_ATTACHMENT_NAME --region=us-central1 --subnets=MY_SUBNET --connection-preference=ACCEPT_MANUAL --producer-accept-list=PROJECT1,PROJECT2 --producer-reject-list=PROJECT3,PROJECT4 --description='default network attachment'
```

- `--subnets`: The subnetworks provided by the consumer for the producers
- `--region`: Region of the network attachment to create. If not specified, you might be…
- `--connection-preference`: The connection preference of network attachment. The value can be set to…
- `--producer-accept-list`: Comma-separated list of Google Cloud project IDs, project numbers, or service…
- `--producer-reject-list`: Comma-separated list of Google Cloud project IDs, project numbers, or service…

Flags: `--description`, `--subnets-region`

### `delete`  ⚠️ write

Delete one or more Google Compute Engine network attachments.

```bash
gcloud compute network-attachments delete NAME …
gcloud compute network-attachments delete NETWORK_ATTACHMENT_NAME --region=us-central1
```

- `--region`: Region of the network attachments to delete. If not specified, you might be…

### `describe`

Describes a Google Compute Engine network attachment.

```bash
gcloud compute network-attachments describe NAME
gcloud compute network-attachments describe NETWORK_ATTACHMENT_NAME --region=us-central1
```

- `--region`: Region of the network attachment to describe. If not specified, you might be…

### `list`

List Google Compute Engine network attachments.

```bash
gcloud compute network-attachments list [NAME …]
gcloud compute network-attachments list
gcloud compute network-attachments list --regions=region-1,region-2
```

- `--regions`: If provided, only resources from the given regions are queried.

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`, `--uri`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine network attachment.

```bash
gcloud compute network-attachments set-iam-policy NETWORK_ATTACHMENT POLICY_FILE
gcloud compute network-attachments set-iam-policy my-network-attachment --region=REGION policy.json
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `test-iam-permissions`

Test IAM permissions for a Compute Engine network attachment.

```bash
gcloud compute network-attachments test-iam-permissions NETWORK_ATTACHMENT --permissions
gcloud compute network-attachments test-iam-permissions my-network-attachment --region=``REGION'' --permissions=compute.networkAttachments.get
```

- `--permissions`: Permissions to be tested.
- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `update`  ⚠️ write

Update a Google Compute Engine network attachment.

```bash
gcloud compute network-attachments update NAME
gcloud compute network-attachments update NETWORK_ATTACHMENT_NAME --region=us-central1 --subnets=MY_SUBNET2 --description='default network attachment' --producer-accept-list=PROJECT5,PROJECT6 --producer-reject-list=PROJECT7,PROJECT8
gcloud compute network-attachments update NETWORK_ATTACHMENT_NAME --region=us-central1 --subnets=MY_SUBNET3
```

- `--region`: Region of the network attachment to update. If not specified, you might be…
- `--subnets`: The subnetworks provided by the consumer for the producers
- `--description`: An optional, textual description for the network attachment.
- `--producer-accept-list`: Comma-separated list of Google Cloud project IDs, project numbers, or service…
- `--producer-reject-list`: Comma-separated list of Google Cloud project IDs, project numbers, or service…

Flags: `--connection-preference`, `--subnets-region`
