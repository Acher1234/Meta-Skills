# `gcloud compute target-ssl-proxies`

List, create, and delete target SSL proxies. Back to [index](index.md).

### `create`  ⚠️ write

Create a target SSL proxy.

```bash
gcloud compute target-ssl-proxies create NAME --backend-service
```

- `--backend-service`: A backend service that will be used for connections to the target SSL proxy.

Flags: `--certificate-map`, `--description`, `--global-ssl-policy`, `--proxy-header`, `--ssl-certificates`, `--ssl-policy`, `--ssl-policy-region`

### `delete`  ⚠️ write

Delete target SSL proxies.

```bash
gcloud compute target-ssl-proxies delete NAME …
```

### `describe`

Display detailed information about a target SSL proxy.

```bash
gcloud compute target-ssl-proxies describe NAME
```

### `list`

List Google Compute Engine target SSL proxies.

```bash
gcloud compute target-ssl-proxies list [NAME …]
gcloud compute target-ssl-proxies list
gcloud compute target-ssl-proxies list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--limit`, `--page-size`, `--regexp`, `--sort-by`

### `test-iam-permissions`

Test IAM permissions for a Compute Engine target SSL proxy.

```bash
gcloud compute target-ssl-proxies test-iam-permissions TARGET_SSL_PROXY --permissions
gcloud compute target-ssl-proxies test-iam-permissions my-target-ssl-proxy --permissions=compute.targetSslProxies.get
```

- `--permissions`: Permissions to test.

### `update`  ⚠️ write

Update a target SSL proxy.

```bash
gcloud compute target-ssl-proxies update NAME
```

Flags: `--backend-service`, `--certificate-map`, `--global-ssl-policy`, `--proxy-header`, `--ssl-certificates`, `--ssl-policy`, `--ssl-policy-region` (+3 more: `--help`)
