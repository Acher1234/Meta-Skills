# `gcloud composer environments`

Create and manage Cloud Composer environments. Back to [index](index.md).

### `check-upgrade`  ⚠️ write

Check that upgrading a Cloud Composer environment does not result in PyPI module conflicts.

```bash
gcloud composer environments check-upgrade ENVIRONMENT
gcloud composer environments check-upgrade env-1 --image-version=composer-1.16.5-airflow-1.10.15
```

- `--location`: Region where Composer environment runs or in which to create the environment.…
- `--image-version`: Upgrade the environment to a later version in-place. The image version…

Flags: `--airflow-version`, `--async`

### `create`  ⚠️ write

Create and initialize a Cloud Composer environment.

```bash
gcloud composer environments create ENVIRONMENT
gcloud composer environments create env-1
gcloud composer environments create env-1 --machine-type=n1-standard-8 --network=my-network
```

- `--location`: Region where Composer environment runs or in which to create the environment.…
- `--zone`: The Compute Engine zone in which the environment will be created. For example…
- `--machine-type`: The Compute Engine…
- `--network`: The Compute Engine Network to which the environment will be connected. If a…

Flags: `--airflow-configs`, `--airflow-database-retention-days`, `--airflow-version`, `--async`, `--cloud-sql-ipv4-cidr`, `--cloud-sql-machine-type`, `--cloud-sql-preferred-zone`, `--cluster-ipv4-cidr`, `--cluster-secondary-range-name`, `--composer-internal-ipv4-cidr-block`, `--composer-network-ipv4-cidr`, `--connection-subnetwork`, `--connection-type`, `--dag-processor-count`, `--dag-processor-cpu`, `--dag-processor-memory`, `--dag-processor-storage`, `--disable-cloud-data-lineage-integration`, `--disable-logs-in-cloud-logging-only`, `--disable-private-builds-only` (+61 more: `--help`)

### `database-failover`  ⚠️ write

Run a database failover operation.

```bash
gcloud composer environments database-failover ENVIRONMENT
gcloud composer environments database-failover environment-1
```

- `--location`: Region where Composer environment runs or in which to create the environment.…

Flags: `--async`

### `delete`  ⚠️ write

Delete one or more Cloud Composer environments.

```bash
gcloud composer environments delete ENVIRONMENTS …
gcloud composer environments delete environment-1
```

- `--location`: Region where Composer environment runs or in which to create the environment.…

Flags: `--async`

### `describe`

Get details about a Cloud Composer environment.

```bash
gcloud composer environments describe ENVIRONMENT
gcloud composer environments describe env-1
```

- `--location`: Region where Composer environment runs or in which to create the environment.…

### `fetch-database-properties`  ⚠️ write

Fetch database properties.

```bash
gcloud composer environments fetch-database-properties ENVIRONMENT
gcloud composer environments fetch-database-properties environment-1
```

- `--location`: Region where Composer environment runs or in which to create the environment.…

### `list`

List the Cloud Composer environments under a project and location.

```bash
gcloud composer environments list
gcloud composer environments list --project=project-1 --locations=us-central1
```

- `--locations`: IDs of the locations or fully qualified identifiers for the locations. To set…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `list-packages`

List all PyPI modules installed in an Airflow worker.

```bash
gcloud composer environments list-packages ENVIRONMENT
gcloud composer environments list-packages myenv
gcloud composer environments list-packages myenv --tree
```

- `--location`: Region where Composer environment runs or in which to create the environment.…
- `--tree`: List PyPI packages, their versions and a dependency tree, as displayed by the…

### `list-upgrades`

List the Cloud Composer image version upgrades for a specific environment.

```bash
gcloud composer environments list-upgrades ENVIRONMENT
gcloud composer environments list-upgrades env-1
gcloud composer environments list-upgrades env-1 --location=us-central1
```

- `--location`: Region where Composer environment runs or in which to create the environment.…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`

### `list-workloads`

List Composer workloads, supported in Composer 3 environments or greater.

```bash
gcloud composer environments list-workloads ENVIRONMENT
gcloud composer environments list-workloads environment-1
```

- `--location`: Region where Composer environment runs or in which to create the environment.…

### `restart-web-server`  ⚠️ write

Restart web server for a Cloud Composer environment.

```bash
gcloud composer environments restart-web-server ENVIRONMENT
gcloud composer environments restart-web-server env-1
```

- `--location`: Region where Composer environment runs or in which to create the environment.…

Flags: `--async`

### `run`  ⚠️ write

Run an Airflow sub-command remotely in a Cloud Composer environment.

```bash
gcloud composer environments run ENVIRONMENT SUBCOMMAND [SUBCOMMAND_NESTED] CMD_ARGS
```

- `--location`: Region where Composer environment runs or in which to create the environment.…

### `update`  ⚠️ write

Update properties of a Cloud Composer environment.

```bash
gcloud composer environments update ENVIRONMENT (--cloud-sql-machine-type \| --disable-high-resilience \| --disable-logs-in-cloud-logging-only \| --disable-private-environment \| …)
gcloud composer environments update env-1 --node-count=8 --remove-labels=production
```

- `--cloud-sql-machine-type`: Cloud SQL machine type used by the Airflow database. The list of available…
- `--disable-high-resilience`: Disable high resilience, supported for Composer 2 Environments.
- `--disable-logs-in-cloud-logging-only`: Disable logs in cloud logging only, supported for Composer 2 Environments.
- `--disable-private-environment`: Enable internet connection from any Composer component, supported in Composer…
- `--location`: Region where Composer environment runs or in which to create the environment.…

Flags: `--airflow-database-retention-days`, `--airflow-version`, `--async`, `--dag-processor-count`, `--dag-processor-cpu`, `--dag-processor-memory`, `--dag-processor-storage`, `--disable-cloud-data-lineage-integration`, `--disable-master-authorized-networks`, `--disable-private-builds-only`, `--disable-scheduled-snapshot-creation`, `--disable-triggerer`, `--disable-vpc-connectivity`, `--enable-cloud-data-lineage-integration`, `--enable-high-resilience`, `--enable-logs-in-cloud-logging-only`, `--enable-master-authorized-networks`, `--enable-private-builds-only`, `--enable-private-environment`, `--enable-scheduled-snapshot-creation` (+49 more: `--help`)
