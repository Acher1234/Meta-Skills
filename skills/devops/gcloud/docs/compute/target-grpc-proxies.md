# `gcloud compute target-grpc-proxies`

Manage Compute Engine target gRPC proxy resources. Back to [index](index.md).

### `create`  ⚠️ write

Create a target gRPC proxy.

```bash
gcloud compute target-grpc-proxies create NAME --url-map
gcloud compute target-grpc-proxies create PROXY_NAME --url-map=URL_MAP
gcloud compute target-grpc-proxies create PROXY_NAME --url-map=URL_MAP --description="default proxy"
```

- `--url-map`: Existing name or URI of a URL map resource (for example, `my-url-map`)…
- `--description`: An optional, textual description for the target gRPC proxy.

Flags: `--global-url-map`, `--url-map-region`, `--validate-for-proxyless`

### `delete`  ⚠️ write

Delete one or more target gRPC proxy.

```bash
gcloud compute target-grpc-proxies delete NAME …
gcloud compute target-grpc-proxies delete PROXY_NAME
```

### `describe`

Display detailed information about a target gRPC proxy.

```bash
gcloud compute target-grpc-proxies describe NAME
gcloud compute target-grpc-proxies describe PROXY_NAME
```

### `list`

List Google Compute Engine target gRPC proxies.

```bash
gcloud compute target-grpc-proxies list [NAME …]
gcloud compute target-grpc-proxies list
gcloud compute target-grpc-proxies list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`
