# `gcloud compute target-tcp-proxies`

List, create, and delete target TCP proxies. Back to [index](index.md).

### `create`  ⚠️ write

Create a target TCP proxy.

```bash
gcloud compute target-tcp-proxies create NAME
```

- `--region`: Region of the target TCP proxy to create. If not specified, you might be…

Flags: `--backend-service`, `--backend-service-region`, `--description`, `--global`, `--global-backend-service`, `--load-balancing-scheme`, `--proxy-bind`, `--proxy-header`

### `delete`  ⚠️ write

Delete target TCP proxies.

```bash
gcloud compute target-tcp-proxies delete NAME …
```

- `--region`: Region of the target TCP proxies to delete. If not specified, you might be…

Flags: `--global`

### `describe`

Display detailed information about a target TCP proxy.

```bash
gcloud compute target-tcp-proxies describe NAME
```

- `--region`: Region of the target TCP proxy to describe. If not specified, you might be…

Flags: `--global`

### `list`

List Google Compute Engine target TCP proxies.

```bash
gcloud compute target-tcp-proxies list [NAME …]
gcloud compute target-tcp-proxies list
gcloud compute target-tcp-proxies list --uri
```

- `--uri`: Print a list of resource URIs instead of the default output, and change the…

Flags: `--filter`, `--global`, `--limit`, `--page-size`, `--regexp`, `--regions`, `--sort-by`

### `test-iam-permissions`

Test IAM permissions for a target TCP proxy.

```bash
gcloud compute target-tcp-proxies test-iam-permissions NAME --permissions
gcloud compute target-tcp-proxies test-iam-permissions my-proxy --permissions=compute.targetTcpProxies.get
```

- `--permissions`: Set of permissions to check for the resource.

### `update`  ⚠️ write

Update a target TCP proxy.

```bash
gcloud compute target-tcp-proxies update NAME
```

Flags: `--backend-service`, `--proxy-header`
