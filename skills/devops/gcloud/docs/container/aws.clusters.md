# `gcloud container aws clusters`

*(DEPRECATED)* Create and manage Anthos clusters on AWS. Back to [index](index.md).

### `create`  ⚠️ write

*(DEPRECATED)* Create an Anthos cluster on AWS.

```bash
gcloud container aws clusters create CLUSTER --aws-region --cluster-version --config-encryption-kms-key-arn --database-encryption-kms-key-arn --fleet-project --iam-instance-profile --pod-address-cidr-blocks --role-arn --service-address-cidr-blocks --subnet-ids --vpc-id
gcloud container aws clusters create my-cluster --location=us-west1 --aws-region=AWS_REGION --cluster-version=CLUSTER_VERSION --database-encryption-kms-key-arn=KMS_KEY_ARN --iam-instance-profile=IAM_INSTANCE_PROFILE --pod-address-cidr-blocks=POD_ADDRESS_CIDR_BLOCKS --role-arn=ROLE_ARN --service-address-cidr-blocks=SERVICE_ADDRESS_CIDR_BLOCKS --subnet-ids=SUBNET_ID --vpc-id=VPC_ID
```

- `--config-encryption-kms-key-arn`: Amazon Resource Name (ARN) of the AWS KMS key to encrypt the user data.
- `--fleet-project`: ID or number of the Fleet host project where the cluster is registered.
- `--aws-region`: AWS region to deploy the cluster.
- `--cluster-version`: Kubernetes version to use for the cluster.
- `--database-encryption-kms-key-arn`: Amazon Resource Name (ARN) of the AWS KMS key to encrypt the cluster secrets.

Flags: `--admin-groups`, `--admin-users`, `--annotations`, `--async`, `--binauthz-evaluation-mode`, `--description`, `--disable-per-node-pool-sg-rules`, `--enable-managed-prometheus`, `--iam-instance-profile`, `--instance-type`, `--location`, `--logging`, `--main-volume-iops`, `--main-volume-kms-key-arn`, `--main-volume-size`, `--main-volume-throughput`, `--main-volume-type`, `--pod-address-cidr-blocks`, `--proxy-secret-arn`, `--proxy-secret-version-id` (+14 more: `--help`)

### `delete`  ⚠️ write

*(DEPRECATED)* Delete an Anthos cluster on AWS.

```bash
gcloud container aws clusters delete CLUSTER
gcloud container aws clusters delete my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--allow-missing`, `--async`, `--ignore-errors`, `--validate-only`

### `describe`

*(DEPRECATED)* Describe an Anthos cluster on AWS.

```bash
gcloud container aws clusters describe CLUSTER
gcloud container aws clusters describe my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

### `get-credentials`

*(DEPRECATED)* Get credentials of an Anthos cluster on AWS.

```bash
gcloud container aws clusters get-credentials CLUSTER
gcloud container aws clusters get-credentials my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--private-endpoint`

### `list`

*(DEPRECATED)* List Anthos clusters on AWS.

```bash
gcloud container aws clusters list
gcloud container aws clusters list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

*(DEPRECATED)* Update an Anthos cluster on AWS.

```bash
gcloud container aws clusters update CLUSTER
gcloud container aws clusters update my-cluster --location=us-west1 --cluster-version=CLUSTER_VERSION
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…
- `--cluster-version`: Kubernetes version to use for the cluster.

Flags: `--admin-groups`, `--admin-users`, `--annotations`, `--async`, `--binauthz-evaluation-mode`, `--config-encryption-kms-key-arn`, `--description`, `--disable-managed-prometheus`, `--disable-per-node-pool-sg-rules`, `--enable-managed-prometheus`, `--enable-per-node-pool-sg-rules`, `--iam-instance-profile`, `--instance-type`, `--logging`, `--proxy-secret-arn`, `--proxy-secret-version-id`, `--role-arn`, `--role-session-name`, `--root-volume-iops`, `--root-volume-kms-key-arn` (+13 more: `--help`)
