# `gcloud apphub applications services`

Manage App Hub Application Services. Back to [index](index.md).

### `create`  ⚠️ write

Create an Apphub application service.

```bash
gcloud apphub applications services create SERVICE --discovered-service
gcloud apphub applications services create my-service --application=my-app --location=us-east1 --discovered-service=my-discovered-service
```

- `--discovered-service`: ID of the discoveredService or fully qualified identifier for the…
- `--location`: The Cloud location for the service. To set the `location` attribute: * provide…
- `--application`: Name for the application To set the `application` attribute: * provide the…

Flags: `--async`, `--business-owners`, `--criticality-type`, `--description`, `--developer-owners`, `--display-name`, `--environment-type`, `--operator-owners`

### `delete`  ⚠️ write

Delete an Apphub application service.

```bash
gcloud apphub applications services delete SERVICE
gcloud apphub applications services delete my-service --application=my-app --location=us-east1
```

- `--location`: The Cloud location for the service. To set the `location` attribute: * provide…
- `--application`: Name for the application To set the `application` attribute: * provide the…

Flags: `--async`

### `describe`

Describe an Apphub application service.

```bash
gcloud apphub applications services describe SERVICE
gcloud apphub applications services describe my-service --application=my-app --location=us-east1
```

- `--location`: The Cloud location for the service. To set the `location` attribute: * provide…
- `--application`: Name for the application To set the `application` attribute: * provide the…

### `list`

List Apphub application services.

```bash
gcloud apphub applications services list --application
gcloud apphub applications services list --application=my-app --location=us-east1
```

- `--application`: ID of the application or fully qualified identifier for the application. To…
- `--location`: The Cloud location for the application. To set the `location` attribute: *…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an Apphub application service.

```bash
gcloud apphub applications services update SERVICE
gcloud apphub applications services update my-service --environment-type=TEST --application=my-app --location=us-east1
```

- `--location`: The Cloud location for the service. To set the `location` attribute: * provide…
- `--environment-type`: Environment Type of the service. _ENVIRONMENT_TYPE_ must be one of:…
- `--application`: Name for the application To set the `application` attribute: * provide the…

Flags: `--async`, `--business-owners`, `--criticality-type`, `--description`, `--developer-owners`, `--display-name`, `--operator-owners`
