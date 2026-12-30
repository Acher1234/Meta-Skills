# `gcloud network-services service-bindings`

Manage Network Services Bindings. Back to [index](index.md).

### `create`  ⚠️ write

Create a service binding.

```bash
gcloud network-services service-bindings create SERVICE_BINDING
gcloud network-services service-bindings create my-service-binding --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--description`

### `delete`  ⚠️ write

Delete service binding.

```bash
gcloud network-services service-bindings delete SERVICE_BINDING
gcloud network-services service-bindings delete my-service-binding --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Describe a service binding.

```bash
gcloud network-services service-bindings describe SERVICE_BINDING
gcloud network-services service-bindings describe my-service-binding --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export a service binding.

```bash
gcloud network-services service-bindings export SERVICE_BINDING
gcloud network-services service-bindings export my-service-binding --destination=my-service-binding.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import a service binding.

```bash
gcloud network-services service-bindings import SERVICE_BINDING
gcloud network-services service-bindings import my-service-binding --source=my-service-binding.yaml --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List service bindings.

```bash
gcloud network-services service-bindings list --location
gcloud network-services service-bindings list --location=global
```

- `--location`: ID of the location or fully qualified identifier for the location. To set the…

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update a service binding.

```bash
gcloud network-services service-bindings update SERVICE_BINDING
gcloud network-services service-bindings update my-service-binding --location=global
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--description`
