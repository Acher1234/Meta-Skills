# `gcloud compute service-attachments`

Manage Compute Engine service attachment resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a Google Compute Engine service attachment.

```bash
gcloud compute service-attachments create NAME --nat-subnets (--producer-forwarding-rule \| --target-service)
gcloud compute service-attachments create SERVICE_ATTACHMENT_NAME --region=us-central1 --producer-forwarding-rule=MY_ILB --connection-preference=ACCEPT_AUTOMATIC --nat-subnets=MY_SUBNET1,MY_SUBNET2
gcloud compute service-attachments create SERVICE_ATTACHMENT_NAME --region=us-central1 --producer-forwarding-rule=MY_ILB --connection-preference=ACCEPT_AUTOMATIC --nat-subnets=MY_SUBNET1,MY_SUBNET2 --description='default service attachment'
```

- `--target-service`: URL of the target service that receives forwarded traffic.
- `--producer-forwarding-rule`: Name or URI of the target internal forwarding rule that receives forwarded…
- `--nat-subnets`: The subnetworks provided by service producer to use for NAT
- `--region`: Region of the service attachment to create. If not specified, you might be…
- `--connection-preference`: This defines the service attachment's connection preference.…

Flags: `--consumer-accept-list`, `--consumer-reject-list`, `--description`, `--domain-names`, `--enable-proxy-protocol`, `--global-producer-forwarding-rule`, `--nat-ips-per-endpoint`, `--nat-subnets-region`, `--producer-forwarding-rule-region`, `--propagated-connection-limit`, `--reconcile-connections`

### `delete`  ⚠️ write

Delete one or more Google Compute Engine service attachments.

```bash
gcloud compute service-attachments delete NAME …
gcloud compute service-attachments delete SERVICE_ATTACHMENT_NAME --region=us-central1
```

- `--region`: Region of the service attachments to delete. If not specified, you might be…

### `describe`

Display details about a Google Compute Engine service attachment.

```bash
gcloud compute service-attachments describe NAME
gcloud compute service-attachments describe SERVICE_ATTACHMENT_NAME --region=us-central1
```

- `--region`: Region of the service attachment to describe. If not specified, you might be…

Flags: `--show-nat-ips`

### `list`

List Google Compute Engine service attachments.

```bash
gcloud compute service-attachments list [NAME …]
gcloud compute service-attachments list
gcloud compute service-attachments list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for a Compute Engine service attachment.

```bash
gcloud compute service-attachments set-iam-policy SERVICE_ATTACHMENT POLICY_FILE
gcloud compute service-attachments set-iam-policy my-service-attachment --region=REGION policy.json
```

- `--region`: The name of the Google Compute Engine region. To set the `region` attribute: *…

### `update`  ⚠️ write

Update a Google Compute Engine service attachment.

```bash
gcloud compute service-attachments update NAME
gcloud compute service-attachments update SERVICE_ATTACHMENT_NAME --region=us-central1 --connection-preference=ACCEPT_MANUAL
gcloud compute service-attachments update SERVICE_ATTACHMENT_NAME --region=us-central1 --connection-preference=ACCEPT_AUTOMATIC --nat-subnets=MY_SUBNET1,MY_SUBNET2 --enable-proxy-protocol --consumer-reject-list=PROJECT_ID1,PROJECT_ID2 --consumer-accept-list=PROJECT_ID3=10,PROJECT_ID4=20
```

- `--region`: Region of the service attachment to update. If not specified, you might be…
- `--connection-preference`: This defines the service attachment's connection preference.…
- `--nat-subnets`: The subnetworks provided by service producer to use for NAT
- `--enable-proxy-protocol`: If True, then enable the proxy protocol which is for supplying client TCP/IP…
- `--consumer-reject-list`: Specifies a comma-separated list of projects/networks/endpoints that are not…

Flags: `--consumer-accept-list`, `--description`, `--nat-ips-per-endpoint`, `--nat-subnets-region`, `--propagated-connection-limit`, `--reconcile-connections`, `--target-service` (+1 more: `--help`)
