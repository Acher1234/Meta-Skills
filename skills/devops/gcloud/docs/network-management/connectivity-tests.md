# `gcloud network-management connectivity-tests`

Manage Network Management ConnectivityTests. Back to [index](index.md).

### `create`  ⚠️ write

Create a new connectivity test.

```bash
gcloud network-management connectivity-tests create CONNECTIVITY_TEST
gcloud network-management connectivity-tests create my-test --source-instance=projects/my-project/zones/us-west-1/instances/my-instance --destination-ip-address=10.142.0.2 --destination-network=projects/my-project/global/networks/peering-network --round-trip
```

- `--source-instance`: A Compute Engine instance URI as the source endpoint.
- `--destination-ip-address`: The IP address of the destination which can be an external or internal IP.
- `--destination-network`: A VPC network URI for the destination endpoint. Used only when the source is…
- `--round-trip`: This boolean controls whether return traces (from the destination to the…

Flags: `--async`, `--bypass-firewall-checks`, `--description`, `--destination-cloud-run-revision`, `--destination-cloud-sql-instance`, `--destination-forwarding-rule`, `--destination-fqdn`, `--destination-gke-master-cluster`, `--destination-gke-pod`, `--destination-instance`, `--destination-port`, `--destination-project`, `--destination-redis-cluster`, `--destination-redis-instance`, `--labels`, `--other-projects`, `--protocol`, `--source-app-engine-version`, `--source-cloud-function`, `--source-cloud-run-job` (+10 more: `--help`)

### `delete`  ⚠️ write

Delete a connectivity test.

```bash
gcloud network-management connectivity-tests delete CONNECTIVITY_TEST
gcloud network-management connectivity-tests delete my-test
```

Flags: `--async`

### `describe`

Describe a connectivity test.

```bash
gcloud network-management connectivity-tests describe CONNECTIVITY_TEST
gcloud network-management connectivity-tests describe my-test
```

### `list`

List connectivity tests.

```bash
gcloud network-management connectivity-tests list
gcloud network-management connectivity-tests list --limit=5
```

- `--limit`: Maximum number of resources to list. The default is *unlimited*. This flag…

Flags: `--filter`, `--page-size`, `--sort-by`

### `rerun`  ⚠️ write

Rerun a connectivity test.

```bash
gcloud network-management connectivity-tests rerun CONNECTIVITY_TEST
gcloud network-management connectivity-tests rerun my-test
```

Flags: `--async`

### `update`  ⚠️ write

Update an existing connectivity test.

```bash
gcloud network-management connectivity-tests update CONNECTIVITY_TEST
gcloud network-management connectivity-tests update my-test --description='update dst addr' --destination-ip-address='10.142.0.3' --round-trip
```

- `--description`: The description of the connectivity test.
- `--destination-ip-address`: The IP address of the destination which can be an external or internal IP.
- `--round-trip`: This boolean controls whether return traces (from the destination to the…

Flags: `--async`, `--bypass-firewall-checks`, `--destination-cloud-run-revision`, `--destination-cloud-sql-instance`, `--destination-forwarding-rule`, `--destination-fqdn`, `--destination-gke-master-cluster`, `--destination-gke-pod`, `--destination-instance`, `--destination-network`, `--destination-port`, `--destination-project`, `--destination-redis-cluster`, `--destination-redis-instance`, `--labels`, `--other-projects`, `--protocol`, `--source-app-engine-version`, `--source-cloud-function`, `--source-cloud-run-job` (+31 more: `--help`)
