# `gcloud compute url-maps`

List, create, and delete URL maps. Back to [index](index.md).

### `add-host-rule`  ⚠️ write

Add a rule to a URL map to map hosts to a path matcher.

```bash
gcloud compute url-maps add-host-rule URL_MAP --hosts --path-matcher-name
gcloud compute url-maps add-host-rule MY-URL-MAP --hosts='*-foo.example.com,example.com' --path-matcher-name=www
```

- `--hosts`: The set of hosts to match requests against. Each host must be a fully…
- `--path-matcher-name`: The name of the path matcher to use if a request matches this host rule. The…
- `--region`: Region of the URL map to operate on. If not specified, you might be prompted…

Flags: `--description`, `--global`

### `add-path-matcher`  ⚠️ write

Add a path matcher to a URL map.

```bash
gcloud compute url-maps add-path-matcher URL_MAP (--default-backend-bucket \| --default-service) --path-matcher-name
gcloud compute url-maps add-path-matcher MY-URL-MAP --path-matcher-name=MY-MATCHER --default-service=MY-DEFAULT-SERVICE --backend-service-path-rules='/search/*=search_service,/images/*=images-service' --backend-bucket-path-rules='/static/*=static-bucket' --new-hosts=example.com '*.example.com'
```

- `--default-backend-bucket`: A backend bucket that will be used for requests that the path matcher cannot…
- `--path-matcher-name`: The name to assign to the path matcher.
- `--default-service`: A backend service that will be used for requests that the path matcher cannot…
- `--region`: Region of the URL map to operate on. If not specified, you might be prompted…
- `--backend-service-path-rules`: Comma-separated list of rules mapping URL request paths to destination backend…

Flags: `--backend-bucket-path-rules`, `--delete-orphaned-path-matcher`, `--description`, `--existing-host`, `--global`, `--new-hosts`, `--path-rules`

### `create`  ⚠️ write

Create a URL map.

```bash
gcloud compute url-maps create URL_MAP (--default-backend-bucket \| --default-service)
gcloud compute url-maps create URL_MAP_NAME --default-service=BACKEND_SERVICE_NAME
gcloud compute url-maps create URL_MAP_NAME --default-service=BACKEND_SERVICE_NAME --region=REGION_NAME
```

- `--default-backend-bucket`: A backend bucket that will be used for requests for which this URL map has no…
- `--default-service`: A backend service that will be used for requests for which this URL map has no…
- `--region`: Region of the URL map to create. If not specified, you might be prompted to…

Flags: `--description`, `--global`

### `delete`  ⚠️ write

Delete URL maps.

```bash
gcloud compute url-maps delete URL_MAP …
```

- `--region`: Region of the URL maps to delete. If not specified, you might be prompted to…

Flags: `--global`

### `describe`

Describe a URL map.

```bash
gcloud compute url-maps describe URL_MAP
```

- `--region`: Region of the URL map to describe. If not specified, you might be prompted to…

Flags: `--global`

### `edit`  ⚠️ write

Modify URL maps.

```bash
gcloud compute url-maps edit URL_MAP
```

- `--region`: Region of the URL map to operate on. If not specified, you might be prompted…

Flags: `--global`

### `export`

Export a URL map.

```bash
gcloud compute url-maps export URL_MAP
gcloud compute url-maps export NAME --destination=<path-to-file>
```

- `--region`: Region of the URL map to export. If not specified, you might be prompted to…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…

Flags: `--global`

### `import`  ⚠️ write

Import a URL map.

```bash
gcloud compute url-maps import URL_MAP
gcloud compute url-maps import NAME --source=<path-to-file>
```

- `--region`: Region of the URL map to import. If not specified, you might be prompted to…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…

Flags: `--global`

### `invalidate-cdn-cache`  ⚠️ write

Invalidate specified objects for a URL map in Cloud CDN caches.

```bash
gcloud compute url-maps invalidate-cdn-cache URLMAP
```

Flags: `--async`, `--backend-bucket`, `--backend-service`, `--content-type`, `--global`, `--host`, `--http-status`, `--path`, `--tags`

### `list`

List Google Compute Engine URL maps.

```bash
gcloud compute url-maps list [NAME …]
gcloud compute url-maps list
gcloud compute url-maps list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `list-cdn-cache-invalidations`

List Cloud CDN cache invalidations for a URL map.

```bash
gcloud compute url-maps list-cdn-cache-invalidations URL_MAP
```

Flags: `--global`, `--limit`

### `remove-host-rule`  ⚠️ write

Remove a host rule from a URL map.

```bash
gcloud compute url-maps remove-host-rule URL_MAP --host
gcloud compute url-maps remove-host-rule MY-URL-MAP --host=example.com
```

- `--host`: One of the hosts in the host rule to remove.
- `--region`: Region of the URL map to operate on. If not specified, you might be prompted…

Flags: `--delete-orphaned-path-matcher`, `--global`

### `remove-path-matcher`  ⚠️ write

Remove a path matcher from a URL map.

```bash
gcloud compute url-maps remove-path-matcher URL_MAP --path-matcher-name
gcloud compute url-maps remove-path-matcher MY-URL-MAP --path-matcher-name=MY-MATCHER
```

- `--path-matcher-name`: The name of the path matcher to remove.
- `--region`: Region of the URL map to operate on. If not specified, you might be prompted…

Flags: `--global`

### `set-default-service`  ⚠️ write

Change the default service or default bucket of a URL map.

```bash
gcloud compute url-maps set-default-service URL_MAP (--default-backend-bucket \| --default-service)
```

- `--default-backend-bucket`: A backend bucket that will be used for requests for which this URL map has no…
- `--default-service`: A backend service that will be used for requests for which this URL map has no…
- `--region`: Region of the URL map to operate on. If not specified, you might be prompted…

Flags: `--global`

### `test-iam-permissions`

Test IAM permissions for a Compute Engine URL map.

```bash
gcloud compute url-maps test-iam-permissions URL_MAP --permissions
gcloud compute url-maps test-iam-permissions my-map --permissions=compute.urlMaps.get,compute.urlMaps.update
```

- `--permissions`: The set of permissions to check for the resource.

Flags: `--global`

### `validate`

Validate a URL map.

```bash
gcloud compute url-maps validate
gcloud compute url-maps validate --source=<path-to-file>
```

- `--region`: Region of the URL map to validate.
- `--source`: Path to a YAML file containing configuration export data. The YAML file must…

Flags: `--global`, `--load-balancing-scheme`
