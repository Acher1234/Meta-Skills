# `gcloud apphub applications workloads`

Manage App Hub Application Workloads. Back to [index](index.md).

### `create`  ⚠️ write

Create an Apphub application workload.

```bash
gcloud apphub applications workloads create WORKLOAD --discovered-workload
gcloud apphub applications workloads create my-workload --application=my-app --location=us-east1 --discovered-workload=my-discovered-workload
```

- `--discovered-workload`: ID of the discoveredWorkload or fully qualified identifier for the…
- `--location`: The Cloud location for the workload. To set the `location` attribute: *…
- `--application`: Name for the application To set the `application` attribute: * provide the…

Flags: `--async`, `--business-owners`, `--criticality-type`, `--description`, `--developer-owners`, `--display-name`, `--environment-type`, `--operator-owners`

### `delete`  ⚠️ write

Delete an Apphub application workload.

```bash
gcloud apphub applications workloads delete WORKLOAD
gcloud apphub applications workloads delete my-workload --application=my-app --location=us-east1
```

- `--location`: The Cloud location for the workload. To set the `location` attribute: *…
- `--application`: Name for the application To set the `application` attribute: * provide the…

Flags: `--async`

### `describe`

Describe an Apphub application workload.

```bash
gcloud apphub applications workloads describe WORKLOAD
gcloud apphub applications workloads describe my-workload --application=my-app --location=us-east1
```

- `--location`: The Cloud location for the workload. To set the `location` attribute: *…
- `--application`: Name for the application To set the `application` attribute: * provide the…

### `list`

List Apphub application workloads.

```bash
gcloud apphub applications workloads list --application
gcloud apphub applications workloads list --application=my-app --location=us-east1
```

- `--application`: ID of the application or fully qualified identifier for the application. To…
- `--location`: The Cloud location for the application. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Apphub application workload.

```bash
gcloud apphub applications workloads update WORKLOAD
gcloud apphub applications workloads update my-workload --environment-type=TEST --application=my-app --location=us-east1
```

- `--location`: The Cloud location for the workload. To set the `location` attribute: *…
- `--environment-type`: Environment Type of the workload. _ENVIRONMENT_TYPE_ must be one of:…
- `--application`: Name for the application To set the `application` attribute: * provide the…

Flags: `--async`, `--business-owners`, `--criticality-type`, `--description`, `--developer-owners`, `--display-name`, `--operator-owners`
