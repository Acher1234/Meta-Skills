# `gcloud container attached clusters`

Create and manage Attached clusters. Back to [index](index.md).

### `delete`  ⚠️ write

Delete a registered AttachedCluster resource.

```bash
gcloud container attached clusters delete CLUSTER
gcloud container attached clusters delete my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

Flags: `--allow-missing`, `--async`, `--ignore-errors`, `--validate-only`

### `describe`

Describe an Attached cluster.

```bash
gcloud container attached clusters describe CLUSTER
gcloud container attached clusters describe my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

### `generate-install-manifest`  ⚠️ write

Generate Install Manifest for an Attached cluster.

```bash
gcloud container attached clusters generate-install-manifest CLUSTER --platform-version
gcloud container attached clusters generate-install-manifest my-cluster --location=us-west1 --platform-version=PLATFORM_VERSION
gcloud container attached clusters generate-install-manifest my-cluster --location=us-west1 --platform-version=PLATFORM_VERSION --output-file=manifest.yaml
```

- `--platform-version`: Platform version to use for the cluster. To retrieve a list of valid versions,…
- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…
- `--output-file`: Path to the output file to store manifest.

Flags: `--proxy-secret-name`, `--proxy-secret-namespace`

### `get-credentials`

*(DEPRECATED)* Get credentials of an Attached cluster.

```bash
gcloud container attached clusters get-credentials CLUSTER
gcloud container attached clusters get-credentials my-cluster --location=us-west1
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…

### `import`  ⚠️ write

Import fleet membership for an Attached cluster.

```bash
gcloud container attached clusters import --context --distribution --fleet-membership --platform-version
gcloud container attached clusters import --location=us-west1 --platform-version=PLATFORM_VERSION --fleet-membership=FLEET_MEMBERSHIP --distribution=DISTRIBUTION --context=CLUSTER_CONTEXT --kubeconfig=KUBECONFIG_PATH
```

- `--platform-version`: Platform version to use for the cluster. To retrieve a list of valid versions,…
- `--fleet-membership`: ID of the fleet_membership or fully qualified identifier for the…
- `--distribution`: Set the base platform type of the cluster to attach. Examples: $ {command}…
- `--context`: Context to use in the kubeconfig.
- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--async`, `--fleet-membership-location`, `--kubeconfig`, `--proxy-secret-name`, `--proxy-secret-namespace`, `--validate-only`

### `list`

List Attached clusters.

```bash
gcloud container attached clusters list
gcloud container attached clusters list --location=us-west1
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `register`  ⚠️ write

Register an Attached cluster.

```bash
gcloud container attached clusters register CLUSTER --context --distribution --fleet-project (--has-private-issuer \| --issuer-url) --platform-version
gcloud container attached clusters register my-cluster --location=us-west1 --platform-version=PLATFORM_VERSION --fleet-project=FLEET_PROJECT_NUM --distribution=DISTRIBUTION --context=CLUSTER_CONTEXT --has-private-issuer
gcloud container attached clusters register my-cluster --location=us-west1 --platform-version=PLATFORM_VERSION --fleet-project=FLEET_PROJECT_NUM --distribution=DISTRIBUTION --context=CLUSTER_CONTEXT --issuer-url=https://ISSUER_URL
```

- `--platform-version`: Platform version to use for the cluster. To retrieve a list of valid versions,…
- `--fleet-project`: ID or number of the Fleet host project where the cluster is registered.
- `--distribution`: Set the base platform type of the cluster to attach. Examples: $ {command}…
- `--context`: Context to use in the kubeconfig.
- `--has-private-issuer`: Indicates no publicly routable OIDC discovery endpoint exists for the…

Flags: `--admin-groups`, `--admin-users`, `--annotations`, `--binauthz-evaluation-mode`, `--description`, `--disable-cloud-monitoring`, `--enable-cloud-monitoring`, `--enable-managed-prometheus`, `--issuer-url`, `--kubeconfig`, `--location`, `--logging`, `--proxy-secret-name`, `--proxy-secret-namespace`, `--system-component-labels`, `--system-component-tolerations`, `--tags`, `--validate-only`

### `update`  ⚠️ write

Update an Attached cluster.

```bash
gcloud container attached clusters update CLUSTER
gcloud container attached clusters update my-cluster --location=us-west1 --description=testcluster
```

- `--location`: Google Cloud location for the cluster. To set the `location` attribute: *…
- `--description`: Description for the cluster.

Flags: `--admin-groups`, `--admin-users`, `--annotations`, `--async`, `--binauthz-evaluation-mode`, `--disable-cloud-monitoring`, `--disable-managed-prometheus`, `--enable-cloud-monitoring`, `--enable-managed-prometheus`, `--logging`, `--platform-version`, `--proxy-secret-name`, `--proxy-secret-namespace`, `--validate-only` (+3 more: `--help`)
