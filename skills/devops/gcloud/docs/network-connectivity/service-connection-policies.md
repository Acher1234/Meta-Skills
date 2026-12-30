# `gcloud network-connectivity service-connection-policies`

Manage Service Connection Policies. Back to [index](index.md).

### `create`  ⚠️ write

Create a new Service Connection Policy.

```bash
gcloud network-connectivity service-connection-policies create SERVICE_CONNECTION_POLICY --subnets --network --service-class
gcloud network-connectivity service-connection-policies create my-service-conn-policy --network="projects/my-project/global/networks/net1" --service-class=my-service-class-ad32fa4b --region=us-central1 --subnets=projects/my-project/regions/us-central1/subnetworks/subnet1 --psc-connection-limit=100 --producer-instance-location=custom-resource-hierarchy-levels --allowed-google-producers-resource-hierarchy-level=projects/my-project
```

- `--network`: ID of the network or fully qualified identifier for the network. To set the…
- `--service-class`: Service class that this policy is created for. E.g. my-service-class-ad32fa4b
- `--subnets`: IDs of the subnetworks or fully qualified identifiers for the subnetworks. To…
- `--region`: For resources [service_connection_policy, subnets], provides fallback value…
- `--psc-connection-limit`: Max number of PSC connections for this policy.

Flags: `--allowed-google-producers-resource-hierarchy-level`, `--async`, `--description`, `--labels`, `--producer-instance-location`

### `delete`  ⚠️ write

Delete a service connection policy.

```bash
gcloud network-connectivity service-connection-policies delete SERVICE_CONNECTION_POLICY
gcloud network-connectivity service-connection-policies delete pol1 --region=us-central1
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a service connection policy.

```bash
gcloud network-connectivity service-connection-policies describe SERVICE_CONNECTION_POLICY
gcloud network-connectivity service-connection-policies describe pol1 --region=us-central1
```

- `--region`: The location Id. To set the `region` attribute: * provide the argument…

### `list`

List service connection policies.

```bash
gcloud network-connectivity service-connection-policies list --region
gcloud network-connectivity service-connection-policies list --region=us-central1
```

- `--region`: ID of the region or fully qualified identifier for the region. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `update`  ⚠️ write

Update a service connection policy.

```bash
gcloud network-connectivity service-connection-policies update SERVICE_CONNECTION_POLICY
gcloud network-connectivity service-connection-policies update my-service-conn-policy --region=us-central1 --psc-connection-limit=5 --subnets=my-subnet --producer-instance-location=custom-resource-hierarchy-levels --allowed-google-producers-resource-hierarchy-level=projects/my-project
```

- `--region`: For resources [service_connection_policy, subnets], provides fallback value…
- `--psc-connection-limit`: Max number of PSC connections for this policy.
- `--subnets`: IDs of the subnetworks or fully qualified identifiers for the subnetworks. To…
- `--producer-instance-location`: Option that determines where the producer instances can be located for which…
- `--allowed-google-producers-resource-hierarchy-level`: List of projects, folders, or orgs where the producer instance can be located…

Flags: `--async`, `--description`, `--labels`
