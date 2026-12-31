# `gcloud container azure clusters`

*(DEPRECATED)* Create and manage Anthos clusters on Azure. Back to [index](index.md).

### `create`  ⚠️ write

*(DEPRECATED)* Create an Anthos cluster on Azure.

```bash
gcloud container azure clusters create CLUSTER --azure-region --cluster-version --fleet-project --pod-address-cidr-blocks --resource-group-id --service-address-cidr-blocks --ssh-public-key --vnet-id
gcloud container azure clusters create my-cluster --location=us-west1 --azure-region=AZURE_REGION --cluster-version=CLUSTER_VERSION --client=CLIENT --pod-address-cidr-blocks=POD_ADDRESS_CIDR_BLOCKS --resource-group-id=RESOURCE_GROUP_ID --ssh-public-key=SSH_PUBLIC_KEY --subnet-id=SUBNET_ID --vnet-id=VNET_ID
```

- `--fleet-project`: ID or number of the Fleet host project where the cluster is registered.
- `--service-address-cidr-blocks`: IP address range for the services IPs in CIDR notation (e.g. 10.0.0.0/8).
- `--azure-region`: Azure location to deploy the cluster. Refer to your Azure subscription for…
- `--cluster-version`: Kubernetes version to use for the cluster.
- `--pod-address-cidr-blocks`: IP address range for the pods in this cluster in CIDR notation (e.g.…

Flags: `--admin-groups`, `--admin-users`, `--annotations`, `--async`, `--azure-application-id`, `--azure-tenant-id`, `--client`, `--config-encryption-key-id`, `--config-encryption-public-key`, `--database-encryption-key-id`, `--description`, `--enable-managed-prometheus`, `--endpoint-subnet-id`, `--location`, `--logging`, `--main-volume-size`, `--proxy-resource-group-id`, `--proxy-secret-id`, `--replica-placements`, `--resource-group-id` (+8 more: `--help`)

### `delete`  ⚠️ write

*(DEPRECATED)* Delete an Anthos cluster on Azure.

```bash
gcloud container azure clusters delete CLUSTER
gcloud container azure clusters delete my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--allow-missing`, `--async`, `--ignore-errors`

### `describe`

*(DEPRECATED)* Describe an Anthos cluster on Azure.

```bash
gcloud container azure clusters describe CLUSTER
gcloud container azure clusters describe my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

### `get-credentials`

*(DEPRECATED)* Get credentials of an Anthos cluster on Azure.

```bash
gcloud container azure clusters get-credentials CLUSTER
gcloud container azure clusters get-credentials my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--private-endpoint`

### `list`

*(DEPRECATED)* List Anthos clusters on Azure.

```bash
gcloud container azure clusters list
gcloud container azure clusters list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

*(DEPRECATED)* Update an Anthos cluster on Azure.

```bash
gcloud container azure clusters update CLUSTER
gcloud container azure clusters update my-cluster --location=us-west1 --cluster-version=CLUSTER_VERSION --client=CLIENT
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…
- `--cluster-version`: Kubernetes version to use for the cluster.
- `--client`: ID of the client or fully qualified identifier for the client. To set the…

Flags: `--admin-groups`, `--admin-users`, `--annotations`, `--async`, `--azure-application-id`, `--azure-tenant-id`, `--description`, `--disable-managed-prometheus`, `--enable-managed-prometheus`, `--logging`, `--ssh-public-key`, `--validate-only`, `--vm-size` (+3 more: `--help`)
