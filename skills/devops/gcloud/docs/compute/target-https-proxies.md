# `gcloud compute target-https-proxies`

List, create, and delete target HTTPS proxies. Back to [index](index.md).

### `create`  ⚠️ write

Create a target HTTPS proxy.

```bash
gcloud compute target-https-proxies create NAME --url-map
gcloud compute target-https-proxies create PROXY_NAME --url-map=URL_MAP --ssl-certificates=SSL_CERTIFICATE
gcloud compute target-https-proxies create PROXY_NAME --url-map=URL_MAP --ssl-certificates=SSL_CERTIFICATE --region=REGION_NAME
```

- `--url-map`: Existing name or URI of a URL map resource (for example, `my-url-map`)…
- `--region`: Region of the target HTTPS proxy to create. If not specified, you might be…
- `--ssl-certificates`: References to at most 15 SSL certificate resources that are used for…

Flags: `--certificate-manager-certificates`, `--certificate-map`, `--description`, `--global`, `--global-ssl-certificates`, `--global-ssl-policy`, `--global-url-map`, `--http-keep-alive-timeout-sec`, `--quic-override`, `--server-tls-policy`, `--ssl-certificates-region`, `--ssl-policy`, `--ssl-policy-region`, `--tls-early-data`, `--url-map-region`

### `delete`  ⚠️ write

Delete target HTTPS proxies.

```bash
gcloud compute target-https-proxies delete NAME …
gcloud compute target-https-proxies delete PROXY_NAME
gcloud compute target-https-proxies delete PROXY_NAME --region=REGION_NAME
```

- `--region`: Region of the target HTTPS proxies to delete. If not specified, you might be…

Flags: `--global`

### `describe`

Display detailed information about a target HTTPS proxy.

```bash
gcloud compute target-https-proxies describe NAME
gcloud compute target-https-proxies describe PROXY_NAME
gcloud compute target-https-proxies describe PROXY_NAME --region=REGION_NAME
```

- `--region`: Region of the target HTTPS proxy to describe. If not specified, you might be…

Flags: `--global`

### `export`

Export a target HTTPS proxy.

```bash
gcloud compute target-https-proxies export NAME
gcloud compute target-https-proxies export NAME --destination=<path-to-file>
```

- `--region`: Region of the target HTTPS proxy to export. If not specified, you might be…
- `--destination`: Path to a YAML file where the configuration will be exported. Alternatively,…

Flags: `--global`

### `import`  ⚠️ write

Import a target HTTPS proxy.

```bash
gcloud compute target-https-proxies import NAME
gcloud compute target-https-proxies import NAME --source=<path-to-file>
gcloud compute target-https-proxies import NAME --source=<path-to-file> --region=REGION_NAME
```

- `--region`: Region of the target HTTPS proxy to import. If not specified, you might be…
- `--source`: Path to a YAML file containing configuration export data. Alternatively, you…

Flags: `--global`

### `list`

List Google Compute Engine target HTTPS proxies.

```bash
gcloud compute target-https-proxies list [NAME …]
gcloud compute target-https-proxies list
gcloud compute target-https-proxies list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `set-quic-override`  ⚠️ write

Set the QUIC override policy for a Compute Engine target HTTPS proxy.

```bash
gcloud compute target-https-proxies set-quic-override TARGET_HTTPS_PROXY --quic-override
gcloud compute target-https-proxies set-quic-override my-target-https-proxy --quic-override=ENABLE
```

- `--quic-override`: QUIC policy for the TargetHttpsProxy resource. _QUIC_OVERRIDE_ must be one of:…

Flags: `--async`

### `update`  ⚠️ write

Update a target HTTPS proxy.

```bash
gcloud compute target-https-proxies update NAME
gcloud compute target-https-proxies update PROXY_NAME --url-map=URL_MAP
gcloud compute target-https-proxies update PROXY_NAME --ssl-certificates=SSL_CERTIFIFCATE
```

- `--region`: Region of the target HTTPS proxy to update. If not specified, you might be…
- `--url-map`: Existing name or URI of a URL map resource (for example, `my-url-map`)…
- `--ssl-certificates`: References to at most 15 SSL certificate resources that are used for…

Flags: `--certificate-manager-certificates`, `--certificate-map`, `--global`, `--global-ssl-certificates`, `--global-ssl-policy`, `--global-url-map`, `--http-keep-alive-timeout-sec`, `--quic-override`, `--server-tls-policy`, `--ssl-certificates-region`, `--ssl-policy`, `--ssl-policy-region`, `--tls-early-data`, `--url-map-region` (+5 more: `--help`)
