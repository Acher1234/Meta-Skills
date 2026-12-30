# `gcloud compute target-http-proxies`

List, create, and delete target HTTP proxies. Back to [index](index.md).

### `create`  ⚠️ write

Create a target HTTP proxy.

```bash
gcloud compute target-http-proxies create NAME --url-map
gcloud compute target-http-proxies create PROXY_NAME --url-map=URL_MAP
gcloud compute target-http-proxies create PROXY_NAME --url-map=URL_MAP --region=REGION_NAME
```

- `--url-map`: Existing name or URI of a URL map resource (for example, `my-url-map`)…
- `--region`: Region of the target HTTP proxy to create. If not specified, you might be…

Flags: `--description`, `--global`, `--global-url-map`, `--http-keep-alive-timeout-sec`, `--url-map-region`

### `delete`  ⚠️ write

Delete target HTTP proxies.

```bash
gcloud compute target-http-proxies delete NAME …
gcloud compute target-http-proxies delete PROXY_NAME
gcloud compute target-http-proxies delete PROXY_NAME --region=REGION_NAME
```

- `--region`: Region of the target HTTP proxies to delete. If not specified, you might be…

Flags: `--global`

### `describe`

Display detailed information about a target HTTP proxy.

```bash
gcloud compute target-http-proxies describe NAME
gcloud compute target-http-proxies describe PROXY_NAME
gcloud compute target-http-proxies describe PROXY_NAME --region=REGION_NAME
```

- `--region`: Region of the target HTTP proxy to describe. If not specified, you might be…

Flags: `--global`

### `export`

Export a target HTTP proxy.

```bash
gcloud compute target-http-proxies export NAME
gcloud compute target-http-proxies export NAME --destination=<path-to-file>
```

- `--region`: Region of the target HTTP proxy to export. If not specified, you might be…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…

Flags: `--global`

### `import`  ⚠️ write

Import a target HTTP proxy.

```bash
gcloud compute target-http-proxies import NAME
gcloud compute target-http-proxies import NAME --source=<path-to-file>
```

- `--region`: Region of the target HTTP proxy to import. If not specified, you might be…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…

Flags: `--global`

### `list`

List Google Compute Engine target HTTP proxies.

```bash
gcloud compute target-http-proxies list [NAME …]
gcloud compute target-http-proxies list
gcloud compute target-http-proxies list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `update`  ⚠️ write

Update a target HTTP proxy.

```bash
gcloud compute target-http-proxies update NAME --url-map
gcloud compute target-http-proxies update PROXY_NAME --url-map=URL_MAP
gcloud compute target-http-proxies update PROXY_NAME --url-map=URL_MAP --region=REGION_NAME
```

- `--url-map`: Existing name or URI of a URL map resource (for example, `my-url-map`)…
- `--region`: Region of the target HTTP proxy to update. If not specified, you might be…

Flags: `--global`, `--global-url-map`, `--http-keep-alive-timeout-sec`, `--url-map-region` (+1 more: `--help`)
