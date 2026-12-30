# `gcloud oracle-database goldengate-deployments`

Manage Goldengate Deployment resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a new GoldengateDeployment.

```bash
gcloud oracle-database goldengate-deployments create GOLDENGATE_DEPLOYMENT --display-name --ogg-data-admin-username --ogg-data-deployment --properties-deployment-type --odb-subnet
gcloud oracle-database goldengate-deployments create my-deployment --location=us-east4 --display-name="my deployment" \
```

- `--odb-subnet`: ID of the odbSubnet or fully qualified identifier for the odbSubnet. To set…
- `--ogg-data-admin-username`: The Goldengate deployment console username.
- `--ogg-data-deployment`: The name given to the Goldengate service deployment. The name must be 1 to 32…
- `--properties-deployment-type`: A valid Goldengate Deployment type. For a list of supported types, use the…
- `--display-name`: The display name for the GoldengateDeployment.

Flags: `--async`, `--gcp-oracle-zone`, `--labels`, `--location`, `--maintenance-config-bundle-release-upgrade-period-days`, `--maintenance-config-interim-release-upgrade-period-days`, `--maintenance-config-is-interim-release-auto-upgrade-enabled`, `--maintenance-config-major-release-upgrade-period-days`, `--maintenance-config-security-patch-upgrade-period-days`, `--maintenance-window-day`, `--maintenance-window-start-hour`, `--odb-network`, `--ogg-data-admin-password`, `--ogg-data-admin-password-secret-version`, `--ogg-data-version`, `--properties-cpu-core-count`, `--properties-description`, `--properties-environment-type`, `--properties-is-auto-scaling-enabled`, `--properties-license-model` (+2 more: `--help`)

### `delete`  ⚠️ write

Delete a GoldengateDeployment. This also deletes any associated Assignments.

```bash
gcloud oracle-database goldengate-deployments delete GOLDENGATE_DEPLOYMENT
gcloud oracle-database goldengate-deployments delete my-deployment --location=us-east4
```

- `--location`: The location id of the goldengateDeployment resource. To set the `location`…

Flags: `--async`, `--request-id`

### `describe`

Get details of a GoldengateDeployment.

```bash
gcloud oracle-database goldengate-deployments describe GOLDENGATE_DEPLOYMENT
gcloud oracle-database goldengate-deployments describe my-deployment --location=us-east4
```

- `--location`: The location id of the goldengateDeployment resource. To set the `location`…

### `list`

List all GoldengateDeployments.

```bash
gcloud oracle-database goldengate-deployments list --location
gcloud oracle-database goldengate-deployments list --location=us-east4
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `start`  ⚠️ write

Start a GoldengateDeployment.

```bash
gcloud oracle-database goldengate-deployments start GOLDENGATE_DEPLOYMENT
gcloud oracle-database goldengate-deployments start my-deployment --location=us-east4
```

- `--location`: The location id of the goldengateDeployment resource. To set the `location`…

Flags: `--async`

### `stop`  ⚠️ write

Stop a GoldengateDeployment.

```bash
gcloud oracle-database goldengate-deployments stop GOLDENGATE_DEPLOYMENT
gcloud oracle-database goldengate-deployments stop my-deployment --location=us-east4
```

- `--location`: The location id of the goldengateDeployment resource. To set the `location`…

Flags: `--async`

### `update`  ⚠️ write

Update labels of a GoldengateDeployment.

```bash
gcloud oracle-database goldengate-deployments update GOLDENGATE_DEPLOYMENT
gcloud oracle-database goldengate-deployments update my-deployment --location=us-east4 --update-labels=env=prod,team=oasis
gcloud oracle-database goldengate-deployments update my-deployment --location=us-east4 --remove-labels=team
```

- `--location`: The location id of the goldengateDeployment resource. To set the `location`…
- `--update-labels`: Update labels value or add key value pair. The labels or tags associated with…
- `--remove-labels`: Remove existing value from map labels. Sets `remove_labels` value. :::…

Flags: `--async`, `--labels`, `--request-id` (+1 more: `--help`)
