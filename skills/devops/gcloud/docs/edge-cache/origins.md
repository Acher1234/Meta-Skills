# `gcloud edge-cache origins`

Interact with and manage EdgeCacheOrigin resources. Back to [index](index.md).

### `create`  ⚠️ write

Create an EdgeCacheOrigin resource.

```bash
gcloud edge-cache origins create ORIGIN --origin-address
gcloud edge-cache origins create my-origin --origin-address="origin.example.com"
```

- `--origin-address`: A fully qualified domain name (FQDN) or IP address reachable over the public…
- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`, `--description`, `--failover-origin`, `--flex-shielding`, `--labels`, `--max-attempts`, `--port`, `--protocol`, `--response-timeout`, `--retry-conditions`

### `delete`  ⚠️ write

Delete an EdgeCacheOrigin resource.

```bash
gcloud edge-cache origins delete ORIGIN
gcloud edge-cache origins delete my-origin
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Show details about an EdgeCacheOrigin resource.

```bash
gcloud edge-cache origins describe ORIGIN
gcloud edge-cache origins describe my-origin
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export an EdgeCacheOrigin resource.

```bash
gcloud edge-cache origins export ORIGIN
gcloud edge-cache origins export my-origin --destination=my-origin.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import an EdgeCacheOrigin resource.

```bash
gcloud edge-cache origins import ORIGIN
gcloud edge-cache origins import my-origin --source=my-origin.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `list`

List all EdgeCacheOrigin resources in a project.

```bash
gcloud edge-cache origins list
gcloud edge-cache origins list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an EdgeCacheOrigin resource.

```bash
gcloud edge-cache origins update ORIGIN
gcloud edge-cache origins update my-origin --origin-address=new-origin.example.com
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--origin-address`: A fully qualified domain name (FQDN) or IP address reachable over the public…

Flags: `--async`, `--description`, `--failover-origin`, `--flex-shielding`, `--labels`, `--max-attempts`, `--port`, `--protocol`, `--response-timeout`, `--retry-conditions`
