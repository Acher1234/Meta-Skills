# `gcloud network-management network-monitoring-providers monitoring-points`

A Monitoring Point is an agent within your network or application infrastructure that sends probes and reports the results to AppNeta. Back to [index](index.md).

### `describe`

Describe a Monitoring Point.

```bash
gcloud network-management network-monitoring-providers monitoring-points describe MONITORING_POINT
gcloud network-management network-monitoring-providers monitoring-points describe my-monitoring-point-id --network-monitoring-provider=my-provider-id --location=global
```

- `--location`: The location id of the monitoringPoint resource. To set the `location`…
- `--network-monitoring-provider`: The networkMonitoringProvider id of the monitoringPoint resource. To set the…

### `download-install-script`  ⚠️ write

Download an installation script for a Monitoring Point.

```bash
gcloud network-management network-monitoring-providers monitoring-points download-install-script --hostname --location --monitoring-point-type --network-monitoring-provider --output-file
gcloud network-management network-monitoring-providers monitoring-points download-install-script --network-monitoring-provider=my-provider --location=global --monitoring-point-type=container --hostname=container-hostname --output-file=compose.container-hostname.tar.gz
gcloud network-management network-monitoring-providers monitoring-points download-install-script --network-monitoring-provider=my-provider --location=global --monitoring-point-type=aws-ec2 --cloud-deployment-type=terraform --hostname=aws-hostname --output-file=terraform.aws-hostname.zip
```

- `--location`: The location of the Network Monitoring Provider (example:, `global`).
- `--network-monitoring-provider`: The ID of the Network Monitoring Provider.
- `--monitoring-point-type`: The type of the Monitoring Point. _MONITORING_POINT_TYPE_ must be one of:…
- `--hostname`: Hostname of the Monitoring Point (example: `test-vm`). Must contain only ASCII…
- `--output-file`: The path to save the downloaded install script.

Flags: `--cloud-deployment-type`, `--dns-server-address`, `--dns-server-secondary-address`, `--domain`, `--gateway-address`, `--netmask`, `--ntp-server-address`, `--ntp-server-secondary-address`, `--password`, `--static-ip-address`, `--time-zone`, `--use-dhcp`

### `download-recreate-install-script`  ⚠️ write

Download an installation script for recreating a Monitoring Point.

```bash
gcloud network-management network-monitoring-providers monitoring-points download-recreate-install-script --location --monitoring-point --network-monitoring-provider --output-file
gcloud network-management network-monitoring-providers monitoring-points download-recreate-install-script --network-monitoring-provider=my-provider --location=global --monitoring-point=my-mp --output-file=script.tar.gz
```

- `--location`: The location of the Network Monitoring Provider (example: `global`).
- `--network-monitoring-provider`: The ID of the Network Monitoring Provider.
- `--monitoring-point`: The ID of the Monitoring Point.
- `--output-file`: The path to save the downloaded install script.

Flags: `--hostname`

### `download-server-connect-config`  ⚠️ write

Download the server connect configuration.

```bash
gcloud network-management network-monitoring-providers monitoring-points download-server-connect-config --location --network-monitoring-provider --output-file
gcloud network-management network-monitoring-providers monitoring-points download-server-connect-config --network-monitoring-provider=my-provider --location=global --output-file=config.zip
```

- `--location`: The location of the Network Monitoring Provider (example: `global`).
- `--network-monitoring-provider`: The ID of the Network Monitoring Provider.
- `--output-file`: The path to save the downloaded server connect configuration.

### `list`

List Monitoring Points.

```bash
gcloud network-management network-monitoring-providers monitoring-points list --network-monitoring-provider
gcloud network-management network-monitoring-providers monitoring-points list --network-monitoring-provider=my-provider-id --location=global
```

- `--network-monitoring-provider`: ID of the networkMonitoringProvider or fully qualified identifier for the…
- `--location`: The location id of the networkMonitoringProvider resource. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
