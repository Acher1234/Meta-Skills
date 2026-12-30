# `gcloud edge-cache services`

Interact with and manage EdgeCacheService resources. Back to [index](index.md).

### `delete`  ⚠️ write

Delete an EdgeCacheService resource.

```bash
gcloud edge-cache services delete SERVICE
gcloud edge-cache services delete my-service
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

Flags: `--async`

### `describe`

Show details about an EdgeCacheService resource.

```bash
gcloud edge-cache services describe SERVICE
gcloud edge-cache services describe my-service
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…

### `export`

Export an EdgeCacheService resource.

```bash
gcloud edge-cache services export SERVICE
gcloud edge-cache services export my-service --destination=my-service.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--destination`: Path to a YAML file where the configuration will be exported. The exported…

### `import`  ⚠️ write

Import an EdgeCacheService resource.

```bash
gcloud edge-cache services import SERVICE
gcloud edge-cache services import my-service --source=my-service.yaml
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--source`: Path to a YAML file containing the configuration export data. The YAML file…

Flags: `--async`

### `invalidate-cache`  ⚠️ write

Invalidate the cache for an EdgeCacheService resource.

```bash
gcloud edge-cache services invalidate-cache SERVICE
gcloud edge-cache services invalidate-cache my-service --tags="status=404" --host="media.example.com"
gcloud edge-cache services invalidate-cache my-service --path="/static/*"
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--tags`: A list of cache tags used to identify cached objects. - Cache tags are…
- `--host`: The hostname to invalidate against. You can specify an exact or wildcard host…
- `--path`: The path to invalidate against. You can specify an exact or wildcard host -…

### `list`

List all EdgeCacheService resources in a project.

```bash
gcloud edge-cache services list
gcloud edge-cache services list
```

Flags: `--filter`, `--limit`, `--page-size`, `--sort-by`, `--uri`

### `update`  ⚠️ write

Update an EdgeCacheService resource.

```bash
gcloud edge-cache services update SERVICE
gcloud edge-cache services update my-service --description="new description"
```

- `--location`: The location Id. To set the `location` attribute: * provide the argument…
- `--description`: Human-readable description of the resource.

Flags: `--async`, `--edge-security-policy`, `--edge-ssl-certificate`, `--enable-logging`, `--labels`, `--logging-sample-rate`, `--require-tls`
