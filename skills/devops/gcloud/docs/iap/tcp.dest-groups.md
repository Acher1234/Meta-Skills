# `gcloud iap tcp dest-groups`

Manage IAP TCP Destination Group resources. Back to [index](index.md).

### `add-iam-policy-binding`  ⚠️ write

Add IAM policy binding to an IAP TCP Tunnel Destination Group resource.

```bash
gcloud iap tcp dest-groups add-iam-policy-binding --dest-group --member --region --role
gcloud iap tcp dest-groups add-iam-policy-binding --member='user:test-user@gmail.com' --role='roles/iap.tunnelResourceAccessor' --dest-group='my-group' --region='us-west1'
gcloud iap tcp dest-groups add-iam-policy-binding --member='allAuthenticatedUsers' --role='roles/iap.tunnelResourceAccessor' --dest-group='my-group' --region='us-west1'
```

- `--region`: Region of the Destination Group.
- `--member`: The principal to add the binding for. Should be of the form…
- `--role`: Role name to assign to the principal. The role name is the complete path of a…
- `--dest-group`: Name of the Destination Group.

Flags: `--condition`, `--condition-from-file`

### `create`  ⚠️ write

Create the IAP TCP Destination Group resource.

```bash
gcloud iap tcp dest-groups create GROUP_NAME --region
gcloud iap tcp dest-groups create GROUP_NAME --region=REGION
gcloud iap tcp dest-groups create GROUP_NAME --region=REGION --ip-range-list=CIDR1,CIDR2
```

- `--region`: Region of the Destination Group.
- `--ip-range-list`: List of ip-ranges in the Destination Group.

Flags: `--fqdn-list`

### `delete`  ⚠️ write

Delete the IAP TCP Destination Group resource.

```bash
gcloud iap tcp dest-groups delete GROUP_NAME --region
gcloud iap tcp dest-groups delete DEST_GROUP_NAME --region=REGION
gcloud iap tcp dest-groups delete DEST_GROUP_NAME --region=REGION --project=PROJECT_ID
```

- `--region`: Region of the Destination Group.

### `describe`

Describe the IAP TCP Destination Group resource.

```bash
gcloud iap tcp dest-groups describe GROUP_NAME --region
gcloud iap tcp dest-groups describe DEST_GROUP_NAME --region=REGION
gcloud iap tcp dest-groups describe DEST_GROUP_NAME --region=REGION --project=PROJECT
```

- `--region`: Region of the Destination Group.

### `get-iam-policy`

Get IAM policy for an IAP TCP Destination Group resource.

```bash
gcloud iap tcp dest-groups get-iam-policy --dest-group --region
gcloud iap tcp dest-groups get-iam-policy --dest-group='my-group' --region='us-west1'
gcloud iap tcp dest-groups get-iam-policy --dest-group='my-group' --region='us-west1'
```

- `--region`: Region of the Destination Group.
- `--dest-group`: Name of the Destination Group.

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list`

Lists the IAP TCP Destination Group resource.

```bash
gcloud iap tcp dest-groups list
gcloud iap tcp dest-groups list
gcloud iap tcp dest-groups list --region=REGION
```

- `--region`: Region of the Destination Group, will list all regions by default

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `remove-iam-policy-binding`  ⚠️ write

Remove IAM policy binding from an IAP TCP Destination Group resource.

```bash
gcloud iap tcp dest-groups remove-iam-policy-binding --dest-group --member --region --role
gcloud iap tcp dest-groups remove-iam-policy-binding --member='user:test-user@gmail.com' --role='roles/iap.tunnelResourceAccessor' --dest-group='my-group' --region='us-west1'
gcloud iap tcp dest-groups remove-iam-policy-binding --member='allAuthenticatedUsers' --role='roles/iap.tunnelResourceAccessor' --dest-group='my-group' --region='us-west1'
```

- `--region`: Region of the Destination Group.
- `--member`: The principal to remove the binding for. Should be of the form…
- `--role`: The role to remove the principal from.
- `--dest-group`: Name of the Destination Group.

Flags: `--all`, `--condition`, `--condition-from-file`

### `set-iam-policy`  ⚠️ write

Set the IAM policy for an IAP TCP Destination Group resource.

```bash
gcloud iap tcp dest-groups set-iam-policy POLICY_FILE --dest-group --region
gcloud iap tcp dest-groups set-iam-policy POLICY_FILE  --dest-group=='my-group' --region='us-west1'
gcloud iap tcp dest-groups set-iam-policy POLICY_FILE --project=PROJECT_ID --dest-group=='my-group' --region='us-west1'
```

- `--region`: Region of the Destination Group.
- `--dest-group`: Name of the Destination Group.

### `update`  ⚠️ write

Update the IAP TCP Destination Group resource.

```bash
gcloud iap tcp dest-groups update GROUP_NAME --region
gcloud iap tcp dest-groups update DEST_GROUP_NAME --region=REGION --ip-range-list=CIDR1,CIDR2
gcloud iap tcp dest-groups update DEST_GROUP_NAME --region=REGION --fqdn-list=FQDN1,FQDN2
```

- `--region`: Region of the Destination Group.
- `--ip-range-list`: List of ip-ranges in the Destination Group.
- `--fqdn-list`: List of FQDNs in the Destination Group.
