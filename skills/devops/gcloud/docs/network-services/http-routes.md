# `gcloud network-services http-routes`

Manage Network Services HttpRoutes. Back to [index](index.md).

### `delete`  ⚠️ write

Delete http route.

```bash
gcloud network-services http-routes delete HTTP_ROUTE
gcloud network-services http-routes delete my-route --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a HTTP route.

```bash
gcloud network-services http-routes describe HTTP_ROUTE
gcloud network-services http-routes describe my-http-route --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export http route.

```bash
gcloud network-services http-routes export HTTP_ROUTE
gcloud network-services http-routes export my-route --destination=my-route.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import http route.

```bash
gcloud network-services http-routes import HTTP_ROUTE
gcloud network-services http-routes import my-route --source=my-route.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List http routes.

```bash
gcloud network-services http-routes list --location
gcloud network-services http-routes list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`
